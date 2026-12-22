import sqlite3
from pathlib import Path
Email = "a"
cred_name = "b"
UserName = "c"
Password = "d"

script_path = Path(__file__).resolve().parent
db_path = script_path / "credentials.db"
con = sqlite3.connect(db_path)
con.row_factory = sqlite3.Row
cur = con.cursor()
# Credential table is created and kept for listing available creds ithout pulling the whole db
def db_setup():
    cur.execute("""
        CREATE TABLE IF NOT EXISTS credentials(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cred_name TEXT NOT NULL
    )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS creds_base(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cred_name TEXT NOT NULL,
            Email TEXT,
            UserName TEXT,
            Password TEXT NOT NULL
    )
    """)
    con.commit()

def store_creds(cred_name, Email, UserName, Password ):
    cur.execute(
        """
        INSERT INTO credentials (cred_name)
        VALUES (?)
        """,
        (cred_name,),
    )

    cur.execute(
        """
        INSERT INTO creds_base (cred_name, Email, UserName, Password)
        VALUES (?, ?, ?, ?)
        """,
        (cred_name, Email, UserName, Password),
    )
    con.commit()

def edit_cred(id, column, change):
    cur.execute(
    f"UPDATE creds_base SET {column} = ? WHERE id = ?",
    (change, id),
    )
    con.commit()

## Retreive sections

def credentials_r(): #credentials is used to list the available stored creds for easy listing
    cur.execute("SELECT id, cred_name FROM creds_base")
    return cur.fetchall()
    # cur.execute("""
    #     SELECT cred_name FROM credentials
    # """)
    # result = cur.fetchall()
    # data = [dict(row) for row in result]
    # credentials = [row["cred_name"] for row in data]
    # return credentials

# pulling the stuff from credsbase
#inp = input(":")
def retreive_creds(inp):
    cur.execute("""
        SELECT * FROM creds_base
        WHERE id = ?
    """,(inp,))
    ret= cur.fetchall()
    data = [dict(row) for row in ret]
    creds_base = data[0]
    return(creds_base)
#print(retreive_creds(inp))

# Deletion
def delete_cred(id):
    cur.execute(
        "DELETE FROM creds_base where id = ?",
        (id,)
    )

    con.commit()
