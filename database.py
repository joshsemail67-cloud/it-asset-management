import sqlite3

def connect_db():
    return sqlite3.connect("assets.db")

def create_table():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS assets (
        asset_id TEXT PRIMARY KEY,
        device_type TEXT NOT NULL,
        assigned_to TEXT,
        department TEXT,
        status TEXT NOT NULL,
        purchase_date TEXT
    )
    """)

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_table()
