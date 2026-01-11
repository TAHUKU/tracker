from database.db import get_connection

def save_history(data):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO history (number, country, operator, timezone, is_foreign)
        VALUES (?, ?, ?, ?, ?)
    """, (
        data["number"],
        data["country"],
        data["operator"],
        data["timezone"],
        int(data["is_foreign"])
    ))

    conn.commit()
    conn.close()
