import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_NAME = os.path.join(BASE_DIR, "tracker.db")

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            number TEXT NOT NULL,
            country TEXT,
            operator TEXT,
            timezone TEXT,
            is_foreign INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()

def save_history(data):
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("""
            INSERT INTO history (number, country, operator, timezone, is_foreign)
            VALUES (?, ?, ?, ?, ?)       
    """,( 
    data["number"],
    data["country"],
    data["operator"],
    data["timezone"],
    1 if data["is_foreign"]
    else 0
 ))

    conn.commit()
    conn.close()
    
    