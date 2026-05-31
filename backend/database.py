import sqlite3

DB_PATH = "database/rythumitra.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def initialize_database():
    conn = get_connection()

    with open("database/schema.sql", "r") as file:
        conn.executescript(file.read())

    conn.commit()
    conn.close()

def get_all_farmers():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM farmers").fetchall()
    conn.close()
    return [dict(row) for row in rows]

def add_farmer(name, district, crop, phone):
    conn = get_connection()
    conn.execute(
        "INSERT INTO farmers (name, district, crop, phone) VALUES (?, ?, ?, ?)",
        (name, district, crop, phone)
    )
    conn.commit()
    conn.close()
