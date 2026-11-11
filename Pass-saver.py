import time
import sys
import json
from pathlib import Path
attempts = 0
pas = "1234"

if pas != "":
    password = str(input("Input password: "))
    while attempts < 2 and password != pas :
        password = str(input ("Try again: "))
        attempts += 1
    if pas != password:
        print("Too many attempts")
        sys.exit() ## had to use this cuz break only works inside a loop 
elif pas == "":
    print("Password is not set")
    pas = ""
    confirm_pas = ":"
    attempts = 0
    while confirm_pas != pas :
        pas = str(input("Input new password: "))
        confirm_pas = str(input("Confirm password: "))
        if confirm_pas != pas :
            print ("Passwords don not match, Please try again")
            time.sleep(2)
        if pas == confirm_pas:
            print ("Password has been set")
        
options = ["Store login credentials","Retrive Stored Login Credentials","Change password","Edit existing login credentials","Delete Credentials"]
number = 1
## Retrive option: this should list stored credentials and print the ones the user wats to access
print ("Available Options")
for option in options:
    print(f"{number}. {option}")
    number += 1
## option 1
select = int (input ("Select from list of available options (1-5)"))
creds = ["Facebook","Instagram","Whatsapp","Google"] ## Has been subbed out with users options
option_pos = select -1
if 1 <= select <= len(options):
    print (options[option_pos])
    # check if stored data exits to prevent overwriting users data
    if Path("data.json").exists(): 
        with open ("data.json", "r") as file:
            data = json.load(file)
        creds_base = data["creds_base"]
        credentials = data["credentials"]
        creds = []
        for item, value in credentials.items():
            creds.append(item)

    else: #new run : Set new varaibles sice there is no stored data to erase or use
        creds_base= {}
        credentials = {}
        creds = []
    #was inside the if branch of option 1 (select = 1). Made it run universally so that retrieve could check if the user has stored something before and exit accordingly if needed
    if select == 1:
        # check if stored data exits to prevent overwriting users data
        if Path("data.json").exists(): 
            with open ("data.json", "r") as file:
                data = json.load(file)
            creds_base = data["creds_base"]
            credentials = data["credentials"]
            print ("Existing data")
            time.sleep(4)
        else: #new run : Set new varaibles since there is no stored data to erase or use
            creds_base= {}
            credentials = {}
            print ("New run")
            time.sleep(4) #was inside the if branc of option 1 (select = 1). Made it run universally so that retrieve could check if the user has stored omething before and exit accordingly

        print ("Store Login Credentials")
        ##sub options
        cred_name = str(input ("Input name for new Credential: "))
        creds_base[cred_name] = {}
        credentials[cred_name] = cred_name
        creds.append(cred_name)
        email = str(input("Input email associated with the credential: "))
        creds_base[cred_name]["Email"] = email
        username = str(input("input the username: "))
        creds_base[cred_name]["UserName"] = username
        password = str(input("input the ssociated password: "))
        creds_base[cred_name]["Password"] = password

        # store in a file 
        data = {
            "credentials" : credentials,
            "creds_base" : creds_base
        }
        with open ("data.json", "w") as file:
            json.dump(data, file , indent = 4)

## retrive
#
    elif select == 2:
        if credentials == {}: # added to detect when nothing has been stored
            print("No credentials have been stored go back and use option 1 to store credentials")
        else :
            print ("Stored Login Credentials")
            number = 0
            attempts = 0
            sel_cred = ""
            len_creds = len(creds)
            option = [len_creds - number for number in range(100) if len_creds-number > 0]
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

    elif select == 3:
        currentpass = ""
        attempts = 0
        while currentpass != pas :
            currentpass=str(input("Input current password: "))
            attempts += 1
            if attempts != 0 and currentpass != pas:
                print("Please try again")
            if attempts > 3 :
                print("Too many attempts")
                sys.exit()

        if currentpass == pas:
            print ("Password Change")
            new_pass = ""
            confirm = ":"
            attempts = 0
            while new_pass != confirm:
                new_pass = str(input("Input new password: "))
                confirm = str(input("Confirm new password: "))
                attempts += 1
                if attempts != 0 and new_pass != confirm :
                    print ("Try again, the passwrods do not match")
                if attempts > 3 :
                    print ("Too many attempts")
                    sys.exit() 
            if new_pass == confirm:
                pas = new_pass
            else :
                sys.exit()
    elif select == 4:
        count = 1
        print ("Edit Exisiting credentials")
        for cred in creds:
            print (f"{count}. {cred}")
            count += 1
        sel_ed = int(input ("Choose exsisting credentials to edit: "))
        seld_ed = creds[sel_ed -1]
        print ("What would you like to edit in the chosen credential" )
        avail = ["Email", "UserName", "Password"]
        count = 1
        for item in avail:
            print (f"{count}.{item}")
            count += 1
        spec_input = int(input(": "))
        spec_rem = avail[spec_input - 1]
        change = str(input(f"Input the new {spec_rem}: "))
        creds_base[seld_ed][spec_rem] = change
        data = {
            "credentials" : credentials,
            "creds_base" : creds_base
        }
        with open ("data.json", "w") as file:
            json.dump(data, file , indent = 4)


    elif select == 5:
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
            data = {
                "credentials" : credentials,
                "creds_base" : creds_base
            }
            with open ("data.json", "w") as file:
                json.dump(data, file , indent = 4)


        
        
    