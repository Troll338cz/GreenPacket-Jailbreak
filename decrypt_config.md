# How to deal with a config file
![1](assets/comic.png)

All you need is the serial number from webui or sticker

# Decrypt
```sh
cat backup.tar|openssl des3 -d -k H5SGS123456789 > backup_out.tar.gz
```

# Encrypt
```sh
cat backup_out.tar.gz|openssl des3 -salt -k H5SGS123456789 > backup_out.tar.gz
```
