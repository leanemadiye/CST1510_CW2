"""
schema.py - Week 10: create the tables.
"""


def create_user_table(conn):
    """Create the users table if it is not there yet."""
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE COLLATE NOCASE,
            password_hash TEXT NOT NULL,
            role TEXT NOT NULL DEFAULT 'user',
            email TEXT,
            gender TEXT,
            date_of_birth TEXT,
            phone_number TEXT
        )
    """)

    # Add new columns to existing databases if they are missing.
    existing_columns = [
        row[1] for row in cur.execute("PRAGMA table_info(users)").fetchall()
    ]

    for column in ["gender", "date_of_birth", "phone_number"]:
        if column not in existing_columns:
            cur.execute(f"ALTER TABLE users ADD COLUMN {column} TEXT")

    conn.commit()

    # Check whether an existing users table already has an email column.
    cur.execute("PRAGMA table_info(users)")
    columns = [column[1] for column in cur.fetchall()]

    if "email" not in columns:
        cur.execute("ALTER TABLE users ADD COLUMN email TEXT")
  
        
    # Prevent two accounts from using the same email address.
    cur.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS idx_users_email
        ON users(email COLLATE NOCASE)
    """)

    conn.commit()
