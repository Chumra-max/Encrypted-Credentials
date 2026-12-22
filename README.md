# Encrypted-Credentials
Work in progress: credentials are currently stored in plain text. Don't use real passwords. The master password is hashed with Argon2. Encryption is planned.

Supports Adding , Editing , Retrieval and deletion of stored credentials
Uses a modular system for easy feature addition and maintainance
Supports changing password (decrypts first then encrypts with new password ) while keeping everything secure
