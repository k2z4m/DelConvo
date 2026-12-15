# =========================================================
# Name: DelConvo
# Developer: k2z4m
# License: GNU Affero General Public License v3.0 (AGPLv3)
# =========================================================
# File: inputs.py
# =========================================================

guild_ID = None
display_name = None

def get_email() -> str:
    email = input("What is your email?: ")

    return email

def get_password() -> str:
    password = input("What is your password?: ")

    return password

def get_guild_ID() -> str:
    global guild_ID

    guild_ID = input("What is the guild (server) ID: ")

    return guild_ID

def get_display_name() -> str:
    global display_name

    display_name = input("What is your display name?: ")

    return display_name

def get_authentication_code() -> str:
    authentication_code = input("Discord required an authentication code. What is the authentication code?: ")

    authentication_code_lenght = len(authentication_code)

    if authentication_code_lenght < 6 or authentication_code_lenght > 6:
        print("The authentication code must be 6 digits long.")

        get_authentication_code()

        return

    elif not authentication_code.isdigit():
        print("The authentication code can only contain digits.")

        get_authentication_code()

        return

    else:
        pass
    
    return authentication_code