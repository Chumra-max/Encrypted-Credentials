# Refractoring
# dependencies
import time
import sys
import json
from pathlib import Path
import argon2
from argon2 import VerifyMismatchError
ph = argon2.PasswordHasher()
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
    hash = ph.hash(pas)
    with open ("pas.json", "w") as pas:
        json.dump(pas, pas)

def verify_pass(password):
    with open("pas.json", "r") as f:
        stored = json.load(f)       
    try:
        ph.verify(stored,password)
        return True
    except VerifyMismatchError:
        return False


def store_creds():
    cred_name = str(input ("Input name for new Credential: "))
    creds_base[cred_name] = {}
    credentials[cred_name] = cred_name
    creds.append(cred_name)
    email = str(input("Input email associated with the credential: "))
    creds_base[cred_name]["Email"] = email
    username = str(input("input the username: "))
    creds_base[cred_name]["UserName"] = username
    password = str(input("input the associated password: "))
    creds_base[cred_name]["Password"] = password
    return creds_bas, credentials

def store():
    data = {
    "credentials" : credentials,
    "creds_base" : creds_base
    }
    with open ("data.json", "w") as file:
        json.dump(data, file , indent = 4)

def retreive_creds():
    if not credentials: # added to detect when nothing has been stored
        print("No credentials have been stored, You need to store credentials first")
        store_creds()
        store()
    else :
        print ("Stored Login Credentials")
        number = 0
        attempts = 0
        sel_cred = ""
        option = range(1, len(creds)+1)
        count = 1
        for cred in creds:
            print (f"{count}. {cred}")
            time.sleep(1)
            count += 1
        attempts = 0
        sel_cred = int(input (("Select credential for retrieval: ")))
        while sel_cred not in option and attempts < 3:
            sel_cred = int(input (("Please Select credential from the list of available options: ")))
            attempts += 1
        if attempts == 2:
            print ("Go back and try again")
            sys.exit() 
        selected = creds[sel_cred-1]
        data = credentials[selected]
        main_data = creds_base[data]
        print (f"you selected : {selected}")
        print ("Rretriving credentials")
        for item , value in main_data.items() :
            print (item ,": ", value)

def delete_cred():
    print ("Delete stored credentials")
    print ("select credential to delete")
    count= 1
    for cred in creds:
        print (f"{count}. {cred}")
        count += 1
    sel_rem = int(input("Select credential to remove: "))
    rem =creds [sel_rem - 1]
    ## remove from credentils
    del credentials[rem]
    #delete from cred_sbase
    del creds_base[rem]
    print (f"removing {rem}")
    creds.remove (rem)
    print (f"Removed {rem}")

password = input("Input pas: ")
verify_pass(password)
if verify_pass : 
    print ("yeah")
if not veirfy_pass:
    print("nah")