import time
import sys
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
    pas = str(input("Input new password: "))
    confirm_pas = str(input("Confirm password: "))
    attempts = 0
    while attempts < 2 and confirm_pas != pas :
        print ("Passwords don not match, Please try again")
        time.sleep(2)
        confirm_pas = str(input("Confirm password: "))
        attempts += 1
    print ("Password has been set")
        
options = ["Retrive Stored Login Credentials","Store login Credentials","Change password","Edit existing login credentials","Delete Credentials"]
number = 1
## Retrive option: this should list stored credentials and print the ones the user wats to access
print ("Available Options")
for option in options:
    print(f"{number}. {option}")
    number += 1
## option 1
select = str (input ("Select from list of available options (1-5)"))
creds = ["Facebook","Instagram","Whatsapp","Google"] ## sub this out with actual options 
if select == "1":
    print ("Stored Login Credentials")
    number = 1
    for cred in creds:
        print (f"{number}. {cred}")
        number += 1
    attempts = 0
    sel_cred = ""
    option = ["1","2","3","4","5"]
    while attempts == 0 and sel_cred not in option :
        sel_cred = str(input (("Select credential for retrieval: ")))
        print (f"You selected: {creds[int(sel_cred) - 1]}")
        attempts += 1
    while attempts == 1 and sel_cred not in option :
        sel_cred = str(input (("Please select an available credential for retrieval")))
        print (f"You selected: {creds[int(sel_cred) - 1]}")
## Build feature - Store credentials 
elif select == "2":
    print ("Store Login Credentials")
    ##sub options
    name = str(input ("Input name for new Credentials: "))
    creds.append (name)
    print (f"Credential {name} created")
elif select == "3":
    currentpass = str(input("Input current password: "))
    print ("Password Change")
    if currentpass == password:
        new_pass = str(input("Input new password: "))
        attempts = 0
        confirm = str(input("Confirm password"))
        while attempts != 3 and new_pass != confirm :
            print (str(input("Passwords do not match try again ")))
            confirm = str(input(": " ))
            attempts += 1
            if new_pass != confirm :
                sys.exit ## for now but later we go back to input new pass 
                ##maybe ill just make a bigger while loop to contin it all
    else:
        attempts = 0
        while attempts != 3 and str(input("Re-enter curent password")):
            attempts += 1
elif select == "4":
    print ("Edit Exisiting credentials")
    for cred in creds:
        print (f"{number}. {cred}")
        number += 1
    sel_ed = str(input ("Choose exsisting credentials to edit"))
    ed = creds [sel_ed - 1]
    str(input ("Input new Credential name: "))
    ## leann how to append stuff to specific positions to complete the skeleton then 

elif select == "5":
    print ("Delete stored credentials")
    print ("select credential to delete")
    number = 1
    for cred in creds:
        print (f"{number}. {cred}")
        number += 1
    sel_rem = int(input("Select credential to remove: "))
    rem =creds [sel_rem - 1]
    print (f"removing {rem}")
    creds.remove (rem)
    print (f"Removed {rem}")
    print (creds)

        
        
    