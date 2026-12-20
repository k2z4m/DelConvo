# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: main.py
# =========================================================

import modules.driver as d
import modules.url as url
import modules.inputs as inputs
import modules.login as login
import modules.channel as channel
import modules.combobox as combobox
import modules.filter as filter
import modules.data as data
import modules.messages as messages
import modules.cryptosave.secret as secret
import assets.ascii as ascii
import modules.auth as auth

import modules.cmd as cmd

import modules.stop as stop

from time import sleep
from json import loads

import threading

def main() -> None:
    try:
        cmd.maximize_window()
        
        print("\n")

        mode = None
        email = None
        password = None
        conversation_ID = None
        display_name = None

        driver, actions = d.create_driver()

        if not driver:
            print("Driver could not be created!")

            stop()

            return

        file_size = secret.get_file_enc_size()

        url.get_login_page(driver)

        t = threading.Thread(target=data.listen, daemon=True, name="data.listen()")

        t.start()

        ascii.ascii()

        print("\nType !help for help.\n")

        if file_size == 0:
            mode = inputs.get_mode()

            email = inputs.get_email()

            password = inputs.get_password()

            conversation_ID = inputs.get_conversation_ID()

            display_name = inputs.get_display_name()

            should_save = data.should_save()

            if should_save:
                data.save_data_with_encryption(email, password, conversation_ID, display_name, mode)

            else:
                print("Your data will not be saved.")

        elif file_size > 0:
            char = input("Do you want to use your encrypted data to log in? (Y/n): ").lower()

            if char == "y":
                data_json_in_bytes = data.get_data_decrypted()

                data_json = loads(data_json_in_bytes)

                email = data_json["email"]
                password = data_json["password"]
                conversation_ID = data_json["conversation_ID"]
                display_name = data_json["display_name"]
                mode = data_json["mode"]

            elif char == "n":
                print("Your encrypted data will not be used.")

                mode = inputs.get_mode()

                email = inputs.get_email()

                password = inputs.get_password()

                conversation_ID = inputs.get_conversation_ID()

                display_name = inputs.get_display_name()

                should_save = data.should_save()

                if should_save:
                    data.save_data_with_encryption(email, password, conversation_ID, display_name, mode)

                else:
                    print("Your data will not be saved.")

            else:
                def retry():
                    global email, password, conversation_ID, display_name, mode
                    
                    char = input("Type 'Y/y' or 'N/n': ").lower()
                
                    if char == 'y':
                        data_json_in_bytes = data.get_data_decrypted()

                        data_json = loads(data_json_in_bytes)

                        email = data_json["email"]
                        password = data_json["password"]
                        conversation_ID = data_json["conversation_ID"]
                        display_name = data_json["display_name"]
                        mode = data_json["mode"]
                
                    elif char == 'n':
                        print("Your encrypted data will not be used.")

                        mode = inputs.get_mode()

                        email = inputs.get_email()

                        password = inputs.get_password()

                        conversation_ID = inputs.get_conversation_ID()

                        display_name = inputs.get_display_name()

                        should_save = data.should_save()

                        if should_save:
                            data.save_data_with_encryption(email, password, conversation_ID, display_name, mode)

                        else:
                            print("Your data will not be saved.")

                    else:
                        retry()

                        return

                retry()

        login.send_email(driver, email)

        login.send_password(driver, password)

        login.get_login(driver)

        is_auth_request = auth.check_required_auth(driver)

        if is_auth_request: # Tries only two times.
            auth_code = inputs.get_authentication_code()

            auth.send_auth_code(driver, auth_code)

            is_auth_logged = auth.get_auth_login(driver)

            if not is_auth_logged:
                auth_code = inputs.get_authentication_code()

                auth.send_auth_code(driver, auth_code)

                is_auth_logged = auth.send_auth_code(driver, auth_code)

                if not is_auth_logged:
                    print("Could not login due authentication errors.")

                    stop.stop()

            auth.get_auth_login(driver)

        url_at_me = url.is_url_at_me(driver)
        url_quest_home = None

        if url_at_me:
            pass

        elif not url_at_me:
            url_quest_home = url.is_url_quest_home(driver)

        elif not url_quest_home:
            print("Could not go to the homepage.")

            d.quit_driver()

            stop.stop()

        if mode.lower() == "guild":
            channel.get_guild(driver, conversation_ID)

        elif mode.lower() == "dm":
            channel.get_dm_or_group_dm(driver, conversation_ID)

        combobox_element = combobox.get_combobox(driver)

        filter.filter_username_listbox(driver)

        combobox.type_in_combobox(combobox_element, display_name)

        filter.filter_displayname_listbox(driver)

        if mode.lower() == "guild":
            messages.delete_messages_in_guild(driver, actions)

        elif mode.lower() == "dm" or "group dm":
            messages.delete_messages_in_dm_or_group_dm(driver, actions)

        sleep(60)

        d.quit_driver(driver)

    except Exception as e:
        print("CRITICAL ERROR: SOMETHING WENT WRONG!")

        print(e)

        d.quit_driver()

if __name__ == "__main__":
    print("Do not start this pogram with this file. Search for the run file to start this program.")