# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: stop.py
# =========================================================

import sys
import modules.driver as d

def stop() -> None:
    print("Program has been stopped. Maybe it was on purpose OR A CRITICAL ERROR OCCURRED!")

    try:
        driver = d.get_driver()

        d.quit_driver(driver)

    except:
        d.quit_driver()
    
    sys.exit(0)