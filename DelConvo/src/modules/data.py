# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: data.py
# =========================================================

from .cryptosave import secret
import modules.listener as listener

from typing import Any
import json
import time
import os

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))

def help() -> None:
    print("\n!help: -How to delete the saved data? = Type !deldata. -How to save new data? = Type !savedata (your old saved data will be deleted!).")

    return

def save_data_with_encryption(email: Any, password: Any, conversation_ID: Any, display_name: Any, mode: Any) -> bool:
    try:
        data_json = {
            "email": email,
            "password": password,
            "conversation_ID": conversation_ID,
            "display_name": display_name,
            'mode': mode
        }

        data_json_encoded_in_str = json.dumps(data_json)

        print("Your data is saved! Type !help to see options - how to delete the saved data / how to save new data .")

        key = secret.generate_key()

        secret.save_key(key)

        data_bytes = secret.data_encrypt(key, data_json_encoded_in_str)

        secret.save_data_in_bytes(data_bytes)

        return True

    except:
        return False

def get_data_decrypted() -> dict:
    try:
        key = secret.get_key()

        data_in_bytes = secret.get_encrypted_data()

        data_in_dict = secret.data_decrypt(key, data_in_bytes)

        return data_in_dict

    except:
        return {}

def should_save() -> bool:
    char = input("Do you want to save your email, password, conversation ID, display name and your mode? It will be saved locally and strong encrypted in a subfolder in this folder. (Y/n): ").lower()

    if char == 'y':
        return True

    elif char == "n":
        return False

    else:
        def retry():
            char = input("Type 'Y/y' or 'N/n': ").lower()
            
            if char == 'y':
                return True
            
            elif char == 'n':
                return False

            else:
                retry()

                return

        retry()

        return
    
def delete_files() -> bool:
    print("Deleting the saved files ...")

    if os.path.exists(rf"{CURRENT_DIR}\cryptosave\secret.key"):
        os.remove(rf"{CURRENT_DIR}\cryptosave\secret.key")

    if os.path.exists(rf"{CURRENT_DIR}\cryptosave\secret.enc"):
        os.remove(rf"{CURRENT_DIR}\cryptosave\secret.enc")

    print("Deleted the saved data.")

def listen() -> str:
    l = listener.start_listener()

    while not l:
        l = listener.start_listener()

        time.sleep(1)

    buffer: str = ""

    time_last = time.time()
    time_now = lambda: time.time()
    time_delta = None

    while True:
        buffer = listener.buffer

        time_delta = time_now() - time_last

        if "!help" in buffer.lower():
            help()

            buffer = ""
            listener.delete_buffer()

            time_last = time.time()

        elif "!deldata" in buffer.lower():
            delete_files()

            buffer = ""
            listener.delete_buffer()

            time_last = time.time()

        if time_delta >= 15:
            buffer = ""
            listener.delete_buffer()

            time_last = time.time()

        time.sleep(0.1)