import base64
import hashlib
import json
import os

import psycopg
from cryptography.fernet import Fernet, InvalidToken
from dotenv import load_dotenv
from psycopg.rows import dict_row

load_dotenv()  # Reads variables from .env into os.environ

# Safer lookup: returns None instead of crashing if missing, or raises a clearer error
db_password = os.getenv("DB_PASSWORD")
if not db_password:
    raise ValueError("DB_PASSWORD is missing. Set it in your environment or .env file.")

con = psycopg.connect(
    host=os.getenv("DB_HOST", "localhost"),
    dbname="vault",
    user="vault",
    password=db_password,
    row_factory=dict_row, # formtted query results as dictionaries cuz of old storage system
    autocommit=True,
)
cipher = None  # palceholder (sets db as locked); to avoid crash when unlock() is run


def db_setup():
    con.execute("""
        CREATE TABLE IF NOT EXISTS creds_base(
            id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            cred_name BYTEA NOT NULL,
            data BYTEA NOT NULL
        )
    """)
    con.execute("""
        CREATE TABLE IF NOT EXISTS meta(
            id INTEGER PRIMARY KEY,
            salt BYTEA NOT NULL,
            verifier BYTEA NOT NULL
        )
    """) # created cred_base for storing encrypted data and meta fo storing salt and verification test


def _make_cipher(master, salt):
    key = hashlib.scrypt(
        master.encode(), salt=salt, n=2**17, r=8, p=1, maxmem=2**28, dklen=32
    )
    return Fernet(base64.urlsafe_b64encode(key)) # helper function; Uses hashlib to generate 32 byte data from master passwor
    # This is then used by fernet as encryption key after 64 bit encryption


def unlock(master):
    """First run sets the master password. Returns False if it is wrong."""
    global cipher
    row = con.execute("SELECT salt, verifier FROM meta WHERE id = 1").fetchone()
    if row is None:
        salt = os.urandom(16)
        cipher = _make_cipher(master, salt)
        con.execute(
            "INSERT INTO meta (id, salt, verifier) VALUES (1, %s, %s)",
            (salt, cipher.encrypt(b"ok")),
        )
        return True
    candidate = _make_cipher(master, row["salt"])
    try:
        candidate.decrypt(row["verifier"])
    except InvalidToken:
        return False
    cipher = candidate
    return True
    # Creates new encryption key if its the first tun
    #Unlocks the vault after verifying password and returns true to the user facing script



def vault_exists():
    return con.execute("SELECT 1 FROM meta WHERE id = 1").fetchone() is not None


def change_master(new):
    """Re-encrypts everything under the new password, all or nothing."""
    global cipher
    salt = os.urandom(16)
    new_cipher = _make_cipher(new, salt)
    with con.transaction():
        rows = con.execute("SELECT id, cred_name, data FROM creds_base").fetchall()
        for row in rows:
            con.execute(
                "UPDATE creds_base SET cred_name = %s, data = %s WHERE id = %s",
                (
                    new_cipher.encrypt(cipher.decrypt(row["cred_name"])),
                    new_cipher.encrypt(cipher.decrypt(row["data"])),
                    row["id"],
                ),
            )
        con.execute(
            "UPDATE meta SET salt = %s, verifier = %s WHERE id = 1",
            (salt, new_cipher.encrypt(b"ok")),
        )
    cipher = new_cipher


def _seal(value):
    return cipher.encrypt(json.dumps(value).encode())


def _unseal(token):
    return json.loads(cipher.decrypt(token))


def store_creds(cred_name, Email, UserName, Password):
    data = {"Email": Email, "UserName": UserName, "Password": Password} # stores cred_data under one python dict
    con.execute(
        "INSERT INTO creds_base (cred_name, data) VALUES (%s, %s)",
        (_seal(cred_name), _seal(data)),
    )


def edit_cred(id, column, change):
    if column not in ("cred_name", "Email", "UserName", "Password"):
        raise ValueError(f"Unknown field: {column}")

    if column == "cred_name":
        con.execute(
            "UPDATE creds_base SET cred_name = %s WHERE id = %s",
            (_seal(change), id),
        )
        return

    row = con.execute("SELECT data FROM creds_base WHERE id = %s", (id,)).fetchone()
    if row is None:
        return
    data = _unseal(row["data"]) # Data is stored in one dictionry so they have to be unseald seperately and sealed, since it cant be replaced once
    data[column] = change
    con.execute("UPDATE creds_base SET data = %s WHERE id = %s", (_seal(data), id))


def credentials_r():
    """Lists ids and names without decrypting the passwords."""
    rows = con.execute("SELECT id, cred_name FROM creds_base ORDER BY id").fetchall()
    return [{"id": r["id"], "cred_name": _unseal(r["cred_name"])} for r in rows]


def retreive_creds(inp):
    """Returns one credential as a dict, or None if the id doesn't exist."""
    row = con.execute("SELECT * FROM creds_base WHERE id = %s", (inp,)).fetchone()
    if row is None:
        return None
    return {
        "id": row["id"],
        "cred_name": _unseal(row["cred_name"]),
        **_unseal(row["data"]),
    }


def delete_cred(id):
    con.execute("DELETE FROM creds_base WHERE id = %s", (id,))
