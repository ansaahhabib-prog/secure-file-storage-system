import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

# ======================
# Cryptographic Utilities
# ======================

def generate_key_from_password(password, salt=None):
    """
    Derive a 256-bit AES key from a password using PBKDF2 (SHA-256).
    """
    if salt is None:
        salt = get_random_bytes(16)

    key = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt,
        100000,
        32
    )
    return key, salt


def encrypt_file(input_path, output_path, key):
    """
    Encrypt a file using AES-256-CBC.
    """
    iv = get_random_bytes(AES.block_size)
    cipher = AES.new(key, AES.MODE_CBC, iv)

    with open(input_path, 'rb') as f:
        plaintext = f.read()

    ciphertext = cipher.encrypt(pad(plaintext, AES.block_size))

    with open(output_path, 'wb') as f:
        f.write(iv + ciphertext)


def decrypt_file(input_path, output_path, key):
    """
    Decrypt a file encrypted using AES-256-CBC.
    """
    with open(input_path, 'rb') as f:
        data = f.read()

    iv = data[:AES.block_size]
    ciphertext = data[AES.block_size:]

    cipher = AES.new(key, AES.MODE_CBC, iv)
    plaintext = unpad(cipher.decrypt(ciphertext), AES.block_size)

    with open(output_path, 'wb') as f:
        f.write(plaintext)
