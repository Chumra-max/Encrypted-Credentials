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
    sys.exit()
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
        
options = ["Retrive Stored Login Credentials","Store login Credentials","Change password","Edit stored login credentials","Delete Credentials"]
number = 1
## Retrive option: this should list stored credentials and print the ones the user wats to access
for option in options:
    print ("Available Options")
    print(f"{number}. {option}")
    number += 1
## option 1
select = str (input ("Select from list of available options (1-5)"))
if select == "1":
    print ("Stored Login Credentials")
    creds = ["Facebook","Instagram","Whatsapp","Google"] ## sub this out with actual options 
    number = 1
    for cred in creds:
        print (f"{number}. {cred}")
        number += 1
    
    sel_cred = ""
    option = ["1","2","3","4","5"]
    while sel_cred not in option :
        sel_cred = str(input (("Select credential for retrieval")))
        print (sel_cred)
        
    