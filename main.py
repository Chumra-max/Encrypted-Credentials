#Running code
import getpass
import sys

import database
import functions


database.db_setup()

def _validate(password, confirm):
    return password == confirm

def new_master():
    while True:
        password = getpass.getpass("Input password (8+ chars: A-Z, a-z, 0-9, !@#): ")
        confirm = getpass.getpass("Confirm password: ")

        error = functions.pass_check(password)
        if error:
            print("\n".join(error))
            continue
        if not _validate(password, confirm):
            print("Passwords do not match")
            continue
        return password

# if not database.vault_exists():
#     print("Set a password")
#     database.unlock(new_master())

for attempts in range(3): #After 3 failed password attempts the program exits
    password = getpass.getpass("Input password: ")
    if database.unlock(password):
        print("Access granted!")
        break
    print("try again")
else:
    print("Too many failed attempts. Locked out.")
    sys.exit()

options = ["Store login credentials","Retrive Stored Login Credentials","Change master Password","Edit existing login credentials","Delete Credentials","Exit"]

while True:
    rows = database.credentials_r() # refreshed every time it loops; so any changes in the db is reflected
    ids = [row["id"] for row in rows]
    credentials = [row["cred_name"] for row in rows]
    print(functions.printoptions_main(options))

    while True:
        try:
            select = int(input("Select an option: "))
            break
        except ValueError:
            print ("Please input a number")
            print(functions.printoptions_main(options))
    if select == 6:
        print("Vault closed")
        break
    if 1 <= select <= 5:
        print (f"you selected: {options[select -1]} ")
        if select in (2, 4, 5) and not credentials:
            print("Nothing stored yet")
        elif select == 1:
            cred_name = input ("Name for new credential: ")
            email = input ("Email: ")
            username = input ("Username: ")
            password = input ("Password: ")
            #credentials, creds_base = functions.new_creds(credentials, creds_base, cred_name, email, username, password)
            database.store_creds(cred_name, email, username, password) #store the creds in the database, completely bypassing functions
        elif select == 2: #Retrieve creds
            print(functions.printoptions_main(credentials)) # print list of availabale creds
            while True:
                try:
                    sel_cred = int(input("select credential to retrieve: "))
                except ValueError:
                    print("please select an option on the list")
                    print(functions.printoptions_main(credentials))
                    continue
                if sel_cred in range (1, len(credentials)+1 ):
                    break
                else:
                    print ("please select an option on the list")
                    print(functions.printoptions_main(credentials)) # loops till valid options is chosen
            #selected, data, main_data = database.retreive_creds(sel_cred, credentials, creds_base)
            main_data = database.retreive_creds(ids[sel_cred - 1])
            selected = credentials[sel_cred-1]
            print (f"you selected : {selected}")
            print ("Retreiving credentials")
            for item , value in main_data.items() :
                if item == "id":
                    continue
                if item == "cred_name":
                    item = "Credential_Name"
                print (f"{item}: {value}")
        elif select == 3:
            print("changing password..")
            while True:
                old_pass = getpass.getpass("Input old password: ")
                if not database.unlock(old_pass):
                    print ("Wrong password ")
                    continue
                else:
                    print("password accepted")
                    database.change_master(new_master())
                    print("Password changed")
                break
        elif select == 4:
            avail = ["Email", "UserName", "Password"]
            print(functions.printoptions_main(credentials))
            sel_ed = input("Select credential to edit: ")
            if not sel_ed.isdecimal() or not 1 <= int(sel_ed) <= len(credentials):
                print("please select an option on the list")
                continue
            sel_ed = int(sel_ed)
            print ("What would you like to edit in the chosen credential" )
            print(functions.printoptions_main(avail))
            spec_input = input(": ")
            if not spec_input.isdecimal() or not 1 <= int(spec_input) <= len(avail):
                print("please select an option on the list")
                continue
            spec_input = int(spec_input)
            change = str(input(f"Input the new {avail[spec_input -1]}: "))
            database.edit_cred(ids[sel_ed - 1], avail[spec_input -1], change)
            # creds_base = functions.edit_creds(credentials,creds_base,sel_ed, spec_input, change)
        elif select == 5:
            print ("Delete stored credentials")
            print(functions.printoptions_main(credentials))
            sel_rem = input("Select credential to remove: ")
            if not sel_rem.isdecimal() or not 1 <= int(sel_rem) <= len(credentials):
                print("please select an option on the list")
                continue
            sel_rem = int(sel_rem)
            #rem,creds_base,credentials = functions.delete_cred(sel_rem, creds_base, credentials)
            rem = credentials[sel_rem - 1]
            print (f"removing {rem}")
            database.delete_cred(ids[sel_rem - 1])
            print (f"Removed {rem}")
    else:
        print ("please select an option on the list: ")
