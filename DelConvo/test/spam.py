# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: spam.py
# =========================================================

# This code is only for tests. Basic code, nothing secret.

import pyautogui
import random
import string
import time

time.sleep(10)

characters = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation

print(characters)

while True:
    pyautogui.write("".join(random.choice(characters) for _ in range(10)), 0.1)

    pyautogui.press("enter")

    time.sleep(0.5)