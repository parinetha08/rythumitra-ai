import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
DB_PATH = BASE_DIR / "database" / "rythumitra.db"
SCHEMA_PATH = BASE_DIR / "database" / "schema.sql"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = get_connection()

    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        conn.executescript(file.read())

    conn.commit()
    conn.close()

def get_all_farmers():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM farmers ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]

def add_farmer(name, district, crop, phone):
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO farmers (name, district, crop, phone) VALUES (?, ?, ?, ?)",
        (name, district, crop, phone)
    )
    conn.commit()
    conn.close()
    return cursor.lastrowid
