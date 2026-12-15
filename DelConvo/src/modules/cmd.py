# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: cmd.py
# =========================================================

import win32gui
import time

def maximize_window() -> bool | None:
    try: 
        hwnd = win32gui.GetForegroundWindow()

        win32gui.ShowWindow(hwnd, 3)

        time.sleep(5)

        return True

    except:
        return False