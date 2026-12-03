#!/usr/bin/env python3import argparse
import hashlib
import os
import sys
import time
import argparse
import requests

SLICE_SIZE = 1048576  # 1 MiB, as used by the web UI


def api(session, base, path, **kw):
    r = session.post(f"{base}/web/v1/update/local/httpslice/{path}", timeout=300, **kw)
    r.raise_for_status()
    j = r.json()
    if j.get("code") != 200:
        raise RuntimeError(f"{path} failed: {j}")
    return j.get("data") or {}


def login(base, user, password):
    r = requests.post(f"{base}/web/v1/user/login",
                      json={"username": user, "password": password}, timeout=30)
    r.raise_for_status()
    j = r.json()
    token = (j.get("data") or {}).get("Authorization")
    if not token:
        raise RuntimeError(f"Login failed: {j.get('msg')}")
    # Accept the value with or without a "Bearer " prefix.
    return token[7:] if token.lower().startswith("bearer ") else token


def file_md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("firmware")
    ap.add_argument("--host", default="192.168.0.1")
    ap.add_argument("--token", default=os.environ.get("CPE_TOKEN"))
    ap.add_argument("--user", default=os.environ.get("CPE_USER"))
    ap.add_argument("--password", default=os.environ.get("CPE_PASSWORD"))
    ap.add_argument("--stale-task", help="old UpdateTaskSessId to clear first (optional)")
    ap.add_argument("--retries", type=int, default=3)
    a = ap.parse_args()
    base = f"http://{a.host}"
    if not a.token:
        if not (a.user and a.password):
            sys.exit("Provide --user/--password (or CPE_USER/CPE_PASSWORD), or --token")
        a.token = login(base, a.user, a.password)
        print("Logged in")
    name = os.path.basename(a.firmware)
    size = os.path.getsize(a.firmware)
    nslices = -(-size // SLICE_SIZE)

    s = requests.Session()
    s.headers.update({
        "accept": "application/json, text/plain, */*",
        "authorization": f"Bearer {a.token}",
        "referer": f"{base}/",
    })

    if a.stale_task:
        api(s, base, "clearupdatetask", json={"UpdateTaskSessId": a.stale_task})
        print("Cleared stale task")

    print(f"{name}: {size} bytes, {nslices} slices")
    data = api(s, base, "newupdatetask", json={
        "FileName": name,
        "FileMd5": file_md5(a.firmware),
        "FileSize": size,
        "FileSliceSize": SLICE_SIZE,
        "FileSliceNum": nslices,
        "UploadSliceConcurrency": 1,
        "CurrentHostUnixSecondTime": int(time.time()),
    })
    sid = data["TaskSessId"]
    print("Task session:", sid)

    with open(a.firmware, "rb") as f:
        for idx in range(nslices):
            chunk = f.read(SLICE_SIZE)
            # Field order/names copied from the capture (including the
            # "CurrentSliecId" spelling, which is what the device expects).
            fields = [
                ("HttpSliceFile", (str(idx), chunk, "application/octet-stream")),
                ("UpdateTaskSessId", (None, sid)),
                ("FileName", (None, name)),
                ("FileSliceNum", (None, str(nslices))),
                ("CurrentSliceSize", (None, str(len(chunk)))),
                ("CurrentSliecId", (None, str(idx + 1))),
                ("CurrentSliceMd5", (None, hashlib.md5(chunk).hexdigest())),
            ]
            for attempt in range(1, a.retries + 1):
                try:
                    api(s, base, "uploadslice", files=fields)
                    break
                except Exception as e:
                    if attempt == a.retries:
                        sys.exit(f"\nSlice {idx + 1} failed: {e}")
                    time.sleep(2)
            print(f"\rUploaded {idx + 1}/{nslices}", end="", flush=True)

    print("\nMerging...")
    api(s, base, "mergeslice", json={"UpdateTaskSessId": sid})
    print("Merge OK. Firmware is on the device. Wait for reboot.")

if __name__ == "__main__":
    main()
