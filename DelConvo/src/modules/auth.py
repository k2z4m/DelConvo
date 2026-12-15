# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: auth.py
# =========================================================

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement

from time import sleep
from random import uniform

def check_required_auth(driver) -> bool:
    try:
        WebDriverWait(driver=driver, timeout=10).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, '[class^="authBox_"]')))

        return True

    except:
        return False

def send_auth_code(driver, auth_code) -> bool:
    try:
        auth_input = WebDriverWait(driver=driver, timeout=10).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, '[autocomplete="one-time-code"]')))

        sleep(0.5)

        for character in auth_code:
            auth_input.send_keys(character)

            sleep(uniform(0.1, 0.3))

        return True

    except:
        return False

def get_auth_login(driver) -> bool:
    try:
        auth_login_element = WebDriverWait(driver=driver, timeout=10).until(expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, '[type="submit"]')))

        auth_login_element.click()

        invalid_element = None

        try:
            invalid_element = WebDriverWait(driver=driver, timeout=10).until(expected_conditions.presence_of_element_located((By.CSS_SELECTOR, '[class*="error_"]')))

        except:
            pass

        if invalid_element:
            print("Your authentication code is wrong or expired. Try again.")

            return False

        return True

    except:
        print("Could not find certain authentication components.")

        return False