# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: listener.py
# =========================================================

import keyboard
import threading
import time

run: bool = False

buffer: str = ""

def listener(flush=False) -> None:
    def on_press(event) -> None:
        global buffer

        buffer += event.name

    keyboard.on_press(on_press)
    keyboard.wait()

def delete_buffer() -> None:
    global buffer

    buffer = ""

    return

def start_listener() -> bool:
    global run

    try:
        run = True

        return True

    except:
        return False

def destroy_listener() -> bool:
    try:
        keyboard.unhook_all()

        return True

    except:
        return False

thread_run: bool = False

def main() -> None:
    global thread_run

    while True:
        if run and thread_run:
            continue

        elif run and not thread_run:
            t = threading.Thread(target=listener(), daemon=True, name="listener")

            t.start()

            thread_run = True

        time.sleep(1)

t_main = threading.Thread(target=main, daemon=True, name="listener_main")

t_main.start()