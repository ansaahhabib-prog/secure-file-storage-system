import sqlite3
import base64
import hashlib
import secrets
from Crypto.Random import get_random_bytes

# ======================
# Authentication & Users
# ======================

def hash_password(password):
    salt = get_random_bytes(16)
    pwd_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        100000,
        32
    )
    return base64.b64encode(salt + pwd_hash).decode('utf-8')


def verify_password(stored_hash, password):
    decoded = base64.b64decode(stored_hash.encode('utf-8'))
    salt = decoded[:16]
    stored_pwd = decoded[16:]

    pwd_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        100000,
        32
    )
    return secrets.compare_digest(pwd_hash, stored_pwd)


def initialize_database(db_name):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            original_filename TEXT,
            encrypted_filename TEXT,
            file_size INTEGER,
            upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()
