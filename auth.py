import hashlib
import os
import sqlite3

def hash_password(password):
    salt = os.urandom(16)
#shaheer password security
    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        100000
    )

    return salt.hex() + ":" + hashed.hex()


def verify_password(password, stored_password):
    salt, saved_hash = stored_password.split(":")

    new_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        bytes.fromhex(salt),
        100000
    )

    return new_hash.hex() == saved_hash


def signup(username, email, password):
    if not username or not email or not password:
        return False, "All fields are required."

    if "@" not in email or "." not in email:
        return False, "Invalid email address."

    if len(password) < 8:
        return False, "Password must be at least 8 characters."

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
            (username, email, hash_password(password))
        )
        conn.commit()
        return True, "Account created successfully."

    except sqlite3.IntegrityError:
        return False, "Email already registered."

    finally:
        conn.close()


def login(email, password):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE email = ?",
        (email,)
    )

    result = cursor.fetchone()
    conn.close()

    if result and verify_password(password, result[0]):
        return True

    return False