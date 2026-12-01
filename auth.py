
import sqlite3
import hashlib
import secrets
from pathlib import Path

# Database location
DB_PATH = Path(__file__).parent / "data" / "users.db"


# Create database and users table
def create_database():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                salt TEXT NOT NULL,
                password_hash TEXT NOT NULL
            )
        """)


# Secure password hashing
def hash_password(password, salt):
    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        bytes.fromhex(salt),
        310000
    ).hex()


# Register new user
def register_user(username, password):
    username = username.strip()

    if len(username) < 3:
        return False, "Username must have at least 3 characters."

    if len(password) < 8:
        return False, "Password must have at least 8 characters."

    salt = secrets.token_hex(16)
    password_hash = hash_password(password, salt)

    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute(
                """
                INSERT INTO users (username, salt, password_hash)
                VALUES (?, ?, ?)
                """,
                (username, salt, password_hash)
            )

        return True, "Registration successful!"

    except sqlite3.IntegrityError:
        return False, "Username already exists. Please choose another."


# Login existing user
def login_user(username, password):
    username = username.strip()

    with sqlite3.connect(DB_PATH) as conn:
        user = conn.execute(
            """
            SELECT salt, password_hash
            FROM users
            WHERE username = ?
            """,
            (username,)
        ).fetchone()

    if user is None:
        return False

    salt, stored_hash = user
    entered_hash = hash_password(password, salt)

    return secrets.compare_digest(entered_hash, stored_hash)
