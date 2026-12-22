#Running code
import functions
import database
import sys

if not functions.pass_exist():
    def validate(password, confirm):
        return password == confirm

    print("Set a password")
    while True:
        password = input("Input password (8+ chars: A-Z, a-z, 0-9, !@#): ")
        confirm = input("Confirm password: ")

        error = functions.pass_check(password)
        if error:
            print("\n".join(error))
            continue
        if not validate(password, confirm):
            print("Passwords do not match")
            continue
        functions.hash_pass(password)
        break

for attempts in range(3):
    password = input("Input password: ")
    verify = functions.verify_pass(password)
    if verify:
        print("Access granted!")
        break
    print("try again")
else:
    print("Too many failed attempts. Locked out.")
    sys.exit()

credentials = functions.first_check() # Retreives available credentials if they exist
rows = functions.first_check()
ids = [row["id"] for row in rows]
credentials = [row["cred_name"] for row in rows]
options = ["Store login credentials","Retrive Stored Login Credentials","Change master Password","Edit existing login credentials","Delete Credentials"]
print(functions.printoptions_main(options))

while True:
    try:
        select = int(input("Select an option: "))
        break
    except ValueError:
        print ("Please input a number")
        print(functions.printoptions_main(options))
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
            print (item ,": ", value)
    elif select == 3:
        print("changing password..")
        while True:
            old_pass = input("Input old password: ")
            verify = functions.verify_pass(old_pass)
            if not verify:
                print ("Wrong password ")
                continue
            else:
                print("password accepted")
                def validate(password, confirm):
                    return password == confirm
                while True:
                    password = input("Input password (8+ chars: A-Z, a-z, 0-9, !@#): ")
                    confirm = input("Confirm password: ")

                    error = functions.pass_check(password)
                    if error:
                        print("\n".join(error))
                        continue
                    if not validate(password, confirm):
                        print("Passwords do not match")
                        continue
                    functions.hash_pass(password)
                    break
            break
    elif select == 4:
        avail = ["Email", "UserName", "Password"]
        print(functions.printoptions_main(credentials))
        sel_ed = int(input("Select credential to edit: "))
        print ("What would you like to edit in the chosen credential" )
        print(functions.printoptions_main(avail))
        spec_input = int(input(": "))
        change = str(input(f"Input the new {avail[spec_input -1]}: "))
        database.edit_cred(ids[sel_ed - 1], avail[spec_input -1], change)
        # creds_base = functions.edit_creds(credentials,creds_base,sel_ed, spec_input, change)
    elif select == 5:
        print ("Delete stored credentials")
        print(functions.printoptions_main(credentials))
        sel_rem = int(input("Select credential to remove: "))
        #rem,creds_base,credentials = functions.delete_cred(sel_rem, creds_base, credentials)
        rem = credentials[sel_rem - 1]
        print (f"removing {rem}")
        database.delete_cred(ids[sel_rem - 1])
        print (f"Removed {rem}")
else:
    print ("please select an option on the list: ")
