import json
import string
import sys
import time
from pathlib import Path

import argon2
from argon2.exceptions import InvalidHash, VerificationError, VerifyMismatchError

import database

ph = argon2.PasswordHasher()


def first_check():
    database.db_setup()  # creates the table only if it's missing
    return database.credentials_r()

def printoptions_main(options):
    enum = []
    for index, option in enumerate(options, start= 1):
        enum.append(f"{index}. {option}")
    return "\n".join(enum)

# def new_creds(credentials, creds_base, cred_name, email, username, password):
#     creds_base[cred_name] = {}
#     credentials[cred_name] = cred_name
#     creds_base[cred_name]["Email"] = email
#     creds_base[cred_name]["UserName"] = username
#     creds_base[cred_name]["Password"] = password
#     return credentials, creds_base
#
# def store(credentials, cred_name, email, username, password):
#     data = {
#     "credentials" : credentials,
#     "creds_base" : creds_base
#     }
#     with open ("data.json", "w") as file:
#         json.dump(data, file , indent = 4)

def retreive_creds(sel_cred, credentials, creds_base):
    if not credentials:
        return False
    else :
        selected = credentials[sel_cred-1]
        data = credentials[selected]
        main_data = creds_base[data]
    return selected, data, main_data

def delete_cred(sel_rem, creds_base, credentials):
    rem = credentials[sel_rem - 1]
    del credentials[rem]
    del creds_base[rem]
    return rem,creds_base,credentials

def pass_check(password):
    error = []
    if len(password) < 8:
        error.append("Password must have at least 8 characters")
    if not any(char.isupper() for char in password):
        error.append("Password must contain at least one uppercase")
    if not any(char.isdigit() for char in password):
        error.append("Password must contain atleast one digit")
    if not any(char in string.punctuation for char in password):
        error.append("Password mut contain at least one special character")
    return error

def verify_pass(password):
    with open("pas.json", "r") as f:
        stored = json.load(f)
    try:
        ph.verify(stored,password)
        return True
    except VerifyMismatchError:
        return False
    except (VerificationError, InvalidHash):
        return False
    except json.JSONDecodeError:
        return False
    except FileNotFoundError:
        return False

def hash_pass(password):
    hash = ph.hash(password)
    with open ("pas.json", "w") as f:
        json.dump(hash, f)

def pass_exist():
    return Path("pas.json").exists()

def edit_creds(credentials, creds_base, sel_ed, spec_input, change ):
    avail = ["Email", "UserName", "Password"]
    seld_ed = credentials[sel_ed -1]
    spec_rem = avail[spec_input - 1]
    creds_base[seld_ed][spec_rem] = change
    return creds_base

#def check_CredNames():
