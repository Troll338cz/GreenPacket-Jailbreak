
# Device support
Currently only H5-200Q1,O5A and "Yes 5G Wireless Fibre Infinite Gateway" has been tested.
Theoretically all of Greenpacket devices (D5H, D2U, ...) that have been developed by the same OEM share a similar codebase and with minor tweaks could work. If you own those devices, testing is welcome.

# Default credentials
| Carrier        | User           | Password  |
| ------------- |:-------------:| -----:|
| Free Market      | admin | admin |
| Free Market      | superadmin | admin |
| O2.CZ      | admin      |   admin   |
| O2.CZ      | superadmin      |   BCTO=O2! [^first]  |
| SIOL | admin      |   Gp3FeMSQ5sj68kDx  |
| SIOL | superadmin      |   usVAQgDzv9qGXeJM |
| Telekom Slovenije | admin      |   admin |
| Telekom Slovenije | superadmin      |   TS@dministrator1234 |
| Yes 5G            | user            | YES@```Uppercase MAC last 3 octets``` |
| Yes 5G            | administrator   | YTLC@```Device SN```! |

[^first]: Only after reset, per-device customized once device connects to ACS 
[^second]: Verification needed

# Tested firmware versions
| Version       | Carrier       |
| ------------- |:-------------:|
| 912.001.604.002 | Telekom Slovenije |
| 912.001.604.145 | O2.cz      |
| 912.001.604.150 | O2.cz [Decrypt backup](./decrypt_config.md)    |
| 912.001.604.057 | WINDTRE     |
| 912.001.604.010 | WINDTRE     |


# New firmware install
> [!IMPORTANT]
> Firmware can be downgraded with caution, all ISP specific configuration will be lost (Users, VLANs and APN)

| Version       | Link       |
| ------------- |:-------------:|
| 912.001.604.10 (Stable 19.08.2025) | [Download][912001604010] |
| 112.00100.103.008 (Old Stable 18.10.2024) | [Download][11200100103008] |
| 112.00100.103.008 Test 0 | [Download][testbuild] |
| 112.00100.103.008 Test 1 | [Download][testbuild_v1] |
| 112.00100.103.008 (Test 2 SSH) | [Download][testbuild_v2] |
| 912.001.604.150 (Unlocked SSH and superadmin) | [Download][testbuild_kyslik_rc1] |
| All Other Firmware | [Download][fwrepo] |

[^third]: Testing done, stable 2+ months!

[912001604010]: https://mega.nz/file/VF03BJDb#4L01Ttoe7RcDCheia_vGYmJp9rqZfksp93EABJgdVfA
[11200100103008]: https://mega.nz/file/VAtwBRgR#DoFqqrWXUO9zBnhg03KDdJsyfv8dNsnMtdzG1azM2qU
[testbuild]: https://mega.nz/file/kR0EgT5T#ki17jTT8YHWLZr6VwpTWgtqKp0Z9-8Hl9frrBmwuEfM
[testbuild_v1]: https://mega.nz/file/QAM1gTKC#vUM0h5xwGgjWGrefpqt3DM0L5ztcZwfT-WEWHYdphk8
[testbuild_v2]: https://mega.nz/file/oRl3BZZa#idcjBzMBzZogjk7ZI2LISmoDMi4z4l5-DEFcXk9GLcQ
[testbuild_kyslik_rc1]: https://mega.nz/file/VYsjXDqa#SGrCKZKTf61nzsgvq4avEucAAzYZMeVY4qGC_72l-e0
[fwrepo]: https://mega.nz/file/VYsjXDqa#SGrCKZKTf61nzsgvq4avEucAAzYZMeVY4qGC_72l-e0


# 🛠️ Disassembly Guide + USB Diagnostic Port
You can disassemble the unit to access micro USB Diagnostic Port.

[Diassembly guide](Disassembly.md)

# TODO
- Detailed documentation of backup file format.
- Automate unlocking root user password with Command shell. [For now here...](https://gist.github.com/L4ky/1a068af8d9e2af3ae5efc3cad8c2a96b#get-root-access)
- Automate export/patch/import of backup. - 1/4 Decrypt done
- Try to fix superadmin password not changing reliably (webserver limitation).
- Find all carriers using supported hardware and their respective credentials/firmware.
