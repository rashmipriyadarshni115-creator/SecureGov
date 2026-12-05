import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "verification_history.db"


def init_registry():
    connection = sqlite3.connect(DB_PATH)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS document_registry (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            filename TEXT NOT NULL,
            document_hash TEXT NOT NULL UNIQUE,
            signature BLOB NOT NULL,
            public_key BLOB NOT NULL,
            registered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()
def register_document(filename, document_hash, signature, public_key):
    connection = sqlite3.connect(DB_PATH)

    try:
        connection.execute(
            """
            INSERT INTO document_registry
            (filename, document_hash, signature, public_key)
            VALUES (?, ?, ?, ?)
            """,
            (filename, document_hash, signature, public_key)
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()
def find_document(document_hash):
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row

    record = connection.execute(
        """
        SELECT * FROM document_registry
        WHERE document_hash = ?
        """,
        (document_hash,)
    ).fetchone()

    connection.close()
    return record
