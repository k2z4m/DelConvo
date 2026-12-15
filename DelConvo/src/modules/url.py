# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: url.py
# =========================================================

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions

def get_login_page(driver) -> None:
    try:
        driver.get("https://discord.com/login")

    except:
        print("Could not go to the discord login page: https://discord.login/ .")

def is_url_at_me(driver) -> bool:
    try:
        WebDriverWait(driver=driver, timeout=10).until(expected_conditions.url_to_be("https://discord.com/channels/@me"))

        print("Went to the https://discord.com/channels/@me page.")

        return True

    except:
        print("Is not on the https://discord.com/channels/@me page.")

        return False

def is_url_quest_home(driver) -> bool:
    try:
        WebDriverWait(driver=driver, timeout=10).until(expected_conditions.url_to_be("https://discord.com/quest-home"))

        print("Went to the https://discord.com/quest-home page.")

        return True

    except:
        print("Is not on the https://discord.com/quest-home page.")

        return False