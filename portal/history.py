import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "verification_history.db"


def save_verification(filename, result):
    connection = sqlite3.connect(DB_PATH)

    connection.execute(
        "INSERT INTO history (filename, result) VALUES (?, ?)",
        (filename, result)
    )

    connection.commit()
    connection.close()


def get_history():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    records = connection.execute(
        "SELECT * FROM history ORDER BY id DESC"
    ).fetchall()

    connection.close()
    return records
