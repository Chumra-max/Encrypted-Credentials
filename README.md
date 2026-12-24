# Encrypted-Credentials
Work in progress: credentials are currently stored in plain text. Don't use real passwords. The master password is hashed with Argon2. Encryption is planned.

Supports Adding , Editing , Retrieval and deletion of stored credentials
Uses a modular system for easy feature addition and maintainance
Supports changing password (decrypts first then encrypts with new password ) while keeping everything secure

Note: This is a postgress version for the DevOps assignment ( migrated from sqlite3)
In this Postgres version, data is encrypted on disk before its sent to postgres to be stored.

This prevents unencrypted data from travelling over the network

The encryption key is generted from the master password using hashlib with salt before being converted and used by fernet

Current local version env is not pushed as it is included in the .gitignore file

Note : Claude was used to migrate the database only due to shot time period, everything else is hand written (for learning purposes)
I still understand and own every part of the AI generated one

Check out the original one: https://github.com/Chumra-max/Encrypted-Credentials/tree/main
