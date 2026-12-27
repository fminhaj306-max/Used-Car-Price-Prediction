
import sqlite3
import bcrypt

DATABASE_NAME = "users.db"


def create_database():
    conn = sqlite3.connect(DATABASE_NAME)

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password BLOB NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def register_user(username, email, password):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    hashed_password = bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    )

    try:
        cursor.execute(
            """INSERT INTO users
            (username, email, password)
            VALUES (?, ?, ?)""",
            (username, email, hashed_password)
        )

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def verify_user(email, password):
    conn = sqlite3.connect(DATABASE_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE email = ?",
        (email,)
    )

    result = cursor.fetchone()
    conn.close()

    if result is None:
        return False

    return bcrypt.checkpw(
        password.encode("utf-8"),
        result[0]
    )
