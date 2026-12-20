# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: guild.py
# =========================================================

from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.common.by import By

def get_guild(driver, guild_ID) -> None:
    try:
        guild_element = WebDriverWait(driver=driver, timeout=10).until(expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, f'[data-list-item-id="guildsnav___{guild_ID}"]')))

        guild_element.click()

    except:
        print("Could not go to the guild (server). Maybe your guild (server) ID is wrong.")

def get_dm_or_group_dm(driver, dm_or_goup_dm_ID) -> None:
    try:
        guild_element = WebDriverWait(driver=driver, timeout=10).until(expected_conditions.element_to_be_clickable((By.CSS_SELECTOR, f'[data-list-item-id^="private-channels-uid_"][data-list-item-id*="___{dm_or_goup_dm_ID}"]')))
        
        guild_element.click()

    except:
        print("Could not go to the DM (direct message) or group DM (group direct message). Maybe your DM (direct message) or group DM (group direct message) ID is wrong.")