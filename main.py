#Running code
import functions
import sys

#functions.hash_pass("mart")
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

credentials, creds_base, creds = functions.first_check()
options = ["Store login credentials","Retrive Stored Login Credentials","Change password","Edit existing login credentials","Delete Credentials"]
def printoptions_main(options):
    num = 1
    for  option in options:
        print(f"{num}. {option}")
        num+=1
printoptions_main(options)

while True:
    try:
        select = int(input("Select an option: "))
        break
    except ValueError:
        print ("Please input a number")
        printoptions_main(options)
if 1 <= select <= 5:
    print (f"you selected: {options[select -1]} ")
    if select == 1:
        cred_name = input ("Name for new cred: ")
        email = input ("Email: ")
        username = input ("Username: ")
        password = input ("Password: ")
        credentials, creds_base = functions.new_creds(credentials, creds_base, cred_name, email, username, password)
        functions.store(credentials, creds_base)
    elif select == 2:
        printoptions_main(credentials)
        while True:
            try:
                sel_cred = int(input("select credential to retrieve: "))
            except ValueError:
                print("please select an option on the list")
                printoptions_main(credentials)
                continue 
            if sel_cred in range (1, len(credentials)+1 ):
                break
            else:
                print ("please select an option on the list")
                printoptions_main(credentials)
        selected, data, main_data = functions.retreive_creds(sel_cred, credentials, creds_base)

        print (f"you selected : {selected}")
        print ("Rretriving credentials")
        for item , value in main_data.items() :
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
        printoptions_main(credentials)
        sel_ed = int(input("Select credential to edit: "))
        print ("What would you like to edit in the chosen credential" )
        printoptions_main(avail)
        spec_input = int(input(": "))
        change = str(input(f"Input the new {avail[spec_input -1]}: "))
        creds_base = functions.edit_creds(credentials,creds_base,sel_ed, spec_input, change)
        print (creds_base)
        #functions.store(credentials, creds_base)

        


       




else:
    print ("please select an option on the list: ")