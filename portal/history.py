import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "verification_history.db"


def init_db():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT,
            result TEXT,
            verified_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def save_verification(filename, result):
    init_db()

    connection = sqlite3.connect(DB_PATH)

    connection.execute(
        "INSERT INTO history (filename, result) VALUES (?, ?)",
        (filename, result)
    )

    connection.commit()
    connection.close()


def get_history():
    init_db()

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    records = connection.execute(
        "SELECT * FROM history ORDER BY id DESC"
    ).fetchall()

    connection.close()

    return records
