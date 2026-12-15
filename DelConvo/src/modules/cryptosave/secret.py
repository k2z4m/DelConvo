# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: secret.py
# =========================================================

from cryptography.fernet import Fernet
from typing import Any
import os

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

def generate_key() -> bool:
    key = Fernet.generate_key()

    return key

def save_key(key: bytes) -> bool:
    if not os.path.exists(rf"{CURRENT_DIR}\secret.key"):
        with open(rf"{CURRENT_DIR}\secret.key", "w"):
            pass

    with open(rf"{CURRENT_DIR}\secret.key", "wb") as f:
        f.write(key)

        return True

def get_key() -> bytes | bool:
    if not os.path.exists(rf"{CURRENT_DIR}\secret.key"):
        print("secret.key doesn't exist.")

        return False

    with open(rf"{CURRENT_DIR}\secret.key", "rb") as f:
        key = f.read()

        return key

def data_encrypt(key: bytes, data: Any) -> bytes:
    f = Fernet(key)

    data_in_bytes = f.encrypt(data.encode())

    return data_in_bytes

def data_decrypt(key: bytes, data_in_bytes: bytes) -> Any:
    f = Fernet(key)

    data = f.decrypt(data_in_bytes)

    return data

def save_data_in_bytes(data_in_bytes: bytes) -> bool:
    if not os.path.exists(rf"{CURRENT_DIR}\secret.enc"):
        with open(rf"{CURRENT_DIR}\secret.enc", "w"):
            pass

    with open(rf"{CURRENT_DIR}\secret.enc", "wb") as f:
        f.write(data_in_bytes)

        return True

def get_encrypted_data() -> bytes:
    if not os.path.exists(rf"{CURRENT_DIR}\secret.enc"):
        print("secret.enc doesn't exist.")

    with open(rf"{CURRENT_DIR}\secret.enc", "rb") as f:
        data_in_bytes = f.read()

        return data_in_bytes

def get_file_enc_size() -> float:
    try:
        if not os.path.exists(rf"{CURRENT_DIR}\secret.enc"):
            return 0

        else:
            FILE = rf"{CURRENT_DIR}\secret.enc"

            FILE_SIZE = os.path.getsize(FILE)

            return FILE_SIZE

    except:
        pass

def get_file_key_size() -> float:
    try:
        if not os.path.exists(rf"{CURRENT_DIR}\secret.key"):
            return 0

        else:
            FILE = rf"{CURRENT_DIR}\secret.key"

            FILE_SIZE = os.path.getsize(FILE)

            return FILE_SIZE

    except:
        pass