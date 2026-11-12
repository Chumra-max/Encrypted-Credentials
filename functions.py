# # def retreive_creds():
# #     if not credentials: # added to detect when nothing has been stored
# #         print("No credentials have been stored, You need to store credentials first")
# #         store_creds()
# #         store()
# #     else :
# #         print ("Stored Login Credentials")
        
# #         attempts = 0
# #         sel_cred = int(input (("Select credential for retrieval: ")))
# #         while sel_cred not in option and attempts < 3:
# #             sel_cred = int(input (("Please Select credential from the list of available options: ")))
# #             attempts += 1
# #         if attempts == 2:
# #             print ("Go back and try again")
# #             sys.exit() 
        
# #         print (f"you selected : {selected}")
# #         print ("Rretriving credentials")
# #         for item , value in main_data.items() :
# #             print (item ,": ", value)

# # def printstored(creds):
# #     number = 0
# #     attempts = 0
# #     sel_cred = ""
# #     option = range(1, len(creds)+1)
# #     count = 1
# #     for cred in creds:
# #         print (f"{count}. {cred}")
# #         time.sleep(1)
# #         count += 1

# # def rrete(selected, data, main_data):
# #     selected = creds[sel_cred-1]
# #     data = credentials[selected]
# #     main_data = creds_base[data]

# def stored_names(credentials):
#     return list(credentials)

# credentials = {
#     "face " : "face",
#     "me": "me" 
# }

# names = stored_names(credentials)
# print(names)

import time
import sys
import json
from pathlib import Path
import argon2
ph = argon2.PasswordHasher()
from argon2.exceptions import VerifyMismatchError, VerificationError, InvalidHash

def first_check():
    # check if stored data exits to prevent overwriting users data
    if Path("data.json").exists(): 
        with open ("data.json", "r") as file:
            data = json.load(file)
        creds_base = data["creds_base"]
        credentials = data["credentials"]
        creds = list(credentials.keys())
    else: #new run : Set new varaibles sice there is no stored data to erase or use
        creds_base= {}
        credentials = {}
        creds = []
    #was inside the if branch of option 1 (select = 1). Made it run universally so that retrieve could check if the user has stored something before and exit accordingly if needed
    return creds_base, credentials, creds

def hash_pass(password):
    hash = ph.hash(password)
    with open ("pas.json", "w") as f:
        json.dump(hash, f)

# running code
# password = input("Input password: ")
# hash_pass(password)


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



# Max_attempts = 3

# for attempts in range(1, Max_attempts+1):
#     password = input ("Insert password: ")
#     if verify_pass(password):
#         print (true)
#         break # will prolly replace ith def main
#     else :
#         remaining = Max_attempts - attempts
#         if remaining > 0:
#             print (f"Try again, {remaining} attempt(s) left " )
# else:
#     print ("false")
    
def new_creds(credentials, creds_base, cred_name, email, username, password):
    creds_base[cred_name] = {}
    credentials[cred_name] = cred_name
    creds_base[cred_name]["Email"] = email
    creds_base[cred_name]["UserName"] = username
    creds_base[cred_name]["Password"] = password
    return credentials, creds_base

# cred_name = input ("Name for new cred: ")
# email = input ("Email: ")
# username = input ("Username")
# password = input ("Password: ")
 
# new_creds(credentials, creds_base, cred_name, email, username, password)


def store(credentials, creds_base):
    data = {
    "credentials" : credentials,
    "creds_base" : creds_base
    }
    with open ("data.json", "w") as file:
        json.dump(data, file , indent = 4)

#
#store(credentials, creds_base)
credentials = {
    "Facebook": "Facebook",
    "Instagram": "Instagram"

}
def print_creds ():
    return [f"{count}.{key}" for count,key in enumerate(credentials, start=1)]
# creds = print_creds()
# print("\n".join(creds))

def retreive_creds(sel_cred, credentials, creds_base):
    if not credentials:
        return False
    else :
        selected = list(credentials)[sel_cred-1]
        data = credentials[selected]
        main_data = creds_base[data]
    return selected, data, main_data

# # running code
# sel_cred = 1
# creds_base= {
#         "Facebook": {
#             "Email": "chuam@gmail.com",
#             "UserName": "Specter",
#             "Password": "Gh0stus3er"
#         },
#         "Instagram": {
#             "Email": "chma@gmail.com",
#             "UserName": "Martin",
#             "Password": "Aem6583"
#         }
# }
# selected, data, main_data = retreive_creds(sel_cred, credentials, creds_base)

# print (f"you selected : {selected}")
# print ("Rretriving credentials")
# for item , value in main_data.items() :
#     print (item ,": ", value)

def delete_cred(sel_rem):
    rem = list(credentials)[sel_rem - 1]
    del credentials[rem]
    del creds_base[rem]
    return rem,creds_base,credentials

# sel_rem = int(input("Select credential to remove: "))
# rem,creds_base,credentials = delete_cred(sel_rem)
# print ("Delete stored credentials")
# print ("select credential to delete")
# print (f"removing {rem}")
# print (f"Removed {rem}")