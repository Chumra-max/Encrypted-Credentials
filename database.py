import sqlite3
from pathlib import Path
email = "a"
cred_name = "b"
username = "c"
password = "d"

script_path = Path(__file__).resolve().parent
db_path = script_path / "credentials.db"
con = sqlite3.connect(db_path)
con.row_factory = sqlite3.Row
cur = con.cursor()
# Credential table is created and kept for listing available creds ithout pulling the whole db
def store_creds(email, cred_name, username, password):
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
            email TEXT,
            username TEXT,
            password TEXT NOT NULL
    )
    """)

    cur.execute(
        """
        INSERT INTO credentials (cred_name)
        VALUES (?)
        """,
        (cred_name,),
    )

    cur.execute(
        """
        INSERT INTO creds_base (cred_name, email, username, password)
        VALUES (?, ?, ?, ?)
        """,
        (cred_name, email, username, password),
    )

    con.commit()
    con.close()

#for table in cur.fetchall():
#        print (table[1])
# columns = [row[1] for row in cur.fetchall()]
# print(columns)





cur.execute("""
    SELECT cred_name FROM credentials
""")
result = cur.fetchall()
data = [dict(row) for row in result]




for credential in data:
    print(credential["cred_name"])
con.close()



# pulling the stuff from credsbase
def retreive_creds(inp):
    cur.execute("""
        SELECT * FROM creds_base
        WHERE id = ?
    """,(inp,))
    ret= cur.fetchall()
    data = [dict(row) for row in ret]
    credentials = data[0]
    print (credentials)
