


"""
db.py - Week 10: how the rest of the project connects to the database.
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "DATA" / "app.db"
DATA_FOLDER = Path(__file__).parent.parent / "DATA"


def connect_database(path=DB_PATH):
    """Open the database and initialise records if needed."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(path)

    cur = conn.cursor()
    cur.execute(
        "SELECT name FROM sqlite_master "
        "WHERE type='table' AND name='records'"
    )
    records_table_exists = cur.fetchone() is not None

    if not records_table_exists:
        csv_file = DATA_FOLDER / "raw.csv"

        if csv_file.exists():
            from app_model.records import load_csv
            load_csv(conn, csv_file)

    return conn
