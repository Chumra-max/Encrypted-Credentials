import time
import sys
import json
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
    if select == 1:
        creds = []
        credsbase= {}
        credentials = {}

        print ("Store Login Credentials")
        ##sub options
        cred_name = str(input ("Input name for new Credential: "))
        credsbase[cred_name] = {}
        credentials[cred_name] = cred_name
        creds.append(cred_name)
        email = str(input("Input email associated with the credential: "))
        credsbase[cred_name]["Email"] = email
        username = str(input("input the username: "))
        credsbase[cred_name]["UserName"] = username
        password = str(input("input the ssociated password: "))
        credsbase[cred_name]["Password"] = password
        number = 0
        attempts = 0
        sel_cred = ""
        len_creds = len(creds)
        option = [len_creds - number for number in range(100) if len_creds-number > 0]
        start = 1
        for cred in creds:
            print (f"{start}. {cred}")
            time.sleep(1)
            start += 1
        attempts = 0
        sel_cred = int(input (("Select credential for retrieval: ")))
        while sel_cred not in options and attempts < 3:
            sel_cred = int(input (("Please Select credential from the list of available options: ")))
            attempts += 1
        if attempts == 2:
            print ("Go back and try again")
            sys.exit()
        # store in a file 
        data = {
            "credentials" : credentials,
            "creds_base" : creds_base
        }
        with open ("data.json", "r") as file:
            json.dump(data, file)

## retrive
    elif select == 2:
        print ("Stored Login Credentials")
        attempts = 0
        sel_cred = ""
        options = []
        options.append(len(creds))
        while int(len(creds)) -number !=0 and int(len(creds)) -number != -1 :
            cal = len(creds) - number
            number +=1
            options.append(cal)
        number = 1
        for cred in creds:
            print (f"{number}. {cred}")
            time.sleep(1)
            number += 1
        attempts = 0
        sel_cred = int(input (("Select credential for retrieval: ")))
        if sel_cred in options:
            first_pass = 1
        while first_pass != 1 and attempts < 3:
            sel_cred = int(input (("Please Select credential from the list of available options: ")))
            attempts += 1
        if attempts >= 2 and sel_cred not in options:
            print ("Go back and try again")
            sys.exit()
        ## stored creds demo 
        selected = creds[sel_cred-1]
        data = credentials[selected]
        main_data = credsbase[data]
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
        avail = ["Email", "Username", "Password"]
        count = 1
        for aiv in avail:
            print (f"{count}.{aiv}")
            count += 1
        spec_input = int(input(": "))
        spec_rem = avail[spec_input - 1]
        change = str(input(f"Input the new {spec_rem}: "))
        creds_base[seld_ed][spec_rem] = change

if select == 5:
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
        print (credentials)
        #delete from credsbase
        del creds_base[rem]
        print (f"removing {rem}")
        creds.remove (rem)
        print (f"Removed {rem}")
        print (creds_base)
        
        
    