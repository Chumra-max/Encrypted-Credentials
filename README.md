# Encrypted-Credentials
Work in progress: credentials are currently stored in plain text. Don't use real passwords. The master password is hashed with Argon2. Encryption is planned.

Supports Adding , Editing , Retrieval and deletion of stored credentials
Uses a modular system for easy feature addition and maintainance
Supports changing password (decrypts first then encrypts with new password ) while keeping everything secure

Note: This is a postgress version for the DevOps assignment ( migrated from sqlite3)

Note : Claude was used to migrate the database only due to shot time period, everything else is hand written (for learning purposes)

Check out the original one: https://github.com/Chumra-max/Encrypted-Credentials/tree/main
