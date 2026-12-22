# Encrypted-Credentials
Stores user credentials and encrypts them
Uses argon2id to hash the master password which is then used to derive the encryption key

Supports Adding , Editing , Retrieval and deletion of stored credentials
Uses a modular system for easy feature addition and maintainance
Supports changing password (decrypts first then encrypts with new password ) while keeping everything secure
