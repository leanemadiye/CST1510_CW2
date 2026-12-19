"""
users.py - Week 10: user accounts and authentication.
"""
import sqlite3

import bcrypt #the library we use for password hashing

# ---- passwords (Week 9) -----------------------------------------------------

def generate_hash(password):
    """Turn a password into a bcrypt hash (returned as text)."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")

def is_valid_hash(password, hashed):
    """True if the password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))

#---SQL: create, read, update, delete...


def add_user(
    conn,
    username,
    password_hash,
    role="user",
    email=None,
    gender=None,
    date_of_birth=None,
    phone_number=None
):
    """INSERT one user into the database."""
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO users (
            username,
            password_hash,
            role,
            email,
            gender,
            date_of_birth,
            phone_number
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """,
        (
            username,
            password_hash,
            role,
            email,
            gender,
            date_of_birth,
            phone_number
        ),
    )

    conn.commit()



def get_user(conn, username):
    """Find one user by username or email."""
    cur = conn.cursor()
    cur.execute(
        """
        SELECT * FROM users
        WHERE username = ? OR email = ? COLLATE NOCASE
        """,
        (username.strip(), username.strip())
    )
    return cur.fetchone()

def get_all_users(conn):
    """SELECT every user."""
    cur = conn.cursor()
    cur.execute("SELECT * FROM users")
    return cur.fetchall()

def update_role(conn, username, new_role):
    """UPDATE one user's role."""
    cur = conn.cursor()
    cur.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()

def delete_user(conn, username):
    """DELETE one user. (Without the WHERE it would delete everybody!)"""
    cur = conn.cursor()
    cur.execute("DELETE FROM users WHERE username = ?", (username,))
    conn.commit()



def register_user(
    conn,
    username,
    password,
    email=None,
    gender=None,
    date_of_birth=None,
    phone_number=None
):
    """Add a new user. Returns (True or False, a message)."""

    username = username.strip()
    email = email.strip().lower() if email else None
    phone_number = phone_number.strip() if phone_number else None

    if username == "":
        return False, "Username cannot be empty."

    if email is None:
        return False, "Email address cannot be empty."

    if "@" not in email or "." not in email.split("@")[-1]:
        return False, "Please enter a valid email address."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    if not date_of_birth:
        return False, "Date of birth is required."

    try:
        add_user(
            conn,
            username,
            generate_hash(password),
            email=email,
            gender=gender,
            date_of_birth=date_of_birth,
            phone_number=phone_number
        )
    except sqlite3.IntegrityError:
        return False, "That username or email is already registered."

    return True, "Registered. You can log in now."

      

def login_user(conn, username, password):
    """Check a username or email and password."""

    login_input = username.strip()

    cur = conn.cursor()

    # First, search using the username.
    cur.execute(
        "SELECT * FROM users WHERE username = ?",
        (login_input,)
    )
    user = cur.fetchone()

    # If not found, search using the email.
    if user is None:
        cur.execute(
            "SELECT * FROM users WHERE email = ? COLLATE NOCASE",
            (login_input,)
        )
        user = cur.fetchone()

    if user is not None and is_valid_hash(password, user[2]):
        return True, "Welcome back!"

    return False, "Wrong username/email or password."

def migrate_users_file(conn, path):
    """Copy the users from the Week 9 users.txt into the database. Returns how many were added."""
    if not path.exists():
        return 0
    added = 0
    with open(path, "r") as file:
        for line in file:
            name, password_hash = line.strip().split(",", 1)
            if get_user(conn, name) is None:
                add_user(conn, name, password_hash)
                added += 1
    return added

