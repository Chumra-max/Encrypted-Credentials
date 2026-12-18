import sqlite3
from pathlib import Path
script_path = Path(__file__).resolve().parent
dp_path = script_path / "credentials.db"
con = sqlite3.connect(db_path)
