import os
import sqlite3
import secrets
from crypto_utils import encrypt_file, decrypt_file, generate_key_from_password

STORAGE_DIR = "secure_storage"

def store_file(db_name, user_id, file_path, password):
    os.makedirs(STORAGE_DIR, exist_ok=True)

    original_name = os.path.basename(file_path)
    encrypted_name = f"enc_{secrets.token_hex(8)}_{original_name}.enc"
    encrypted_path = os.path.join(STORAGE_DIR, encrypted_name)

    key, salt = generate_key_from_password(password)
    encrypt_file(file_path, encrypted_path, key)

    with open(encrypted_path + ".salt", "wb") as f:
        f.write(salt)

    size = os.path.getsize(encrypted_path)

    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO files (user_id, original_filename, encrypted_filename, file_size) VALUES (?, ?, ?, ?)",
        (user_id, original_name, encrypted_name, size)
    )
    conn.commit()
    conn.close()


def retrieve_file(db_name, user_id, file_id, password, output_path):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT original_filename, encrypted_filename FROM files WHERE id=? AND user_id=?",
        (file_id, user_id)
    )
    row = cursor.fetchone()
    conn.close()

    if not row:
        raise Exception("Access denied or file not found")

    original, encrypted = row
    enc_path = os.path.join(STORAGE_DIR, encrypted)

    with open(enc_path + ".salt", "rb") as f:
        salt = f.read()

    key, _ = generate_key_from_password(password, salt)
    decrypt_file(enc_path, output_path or original, key)
