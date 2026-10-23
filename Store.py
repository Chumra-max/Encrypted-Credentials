##Store
import time
import sys
select = input(": ")
creds = []
credsbase= {}
facebook = {
"Email": "chumara126@gmail.com",
"UserName": "Martin",
"Password": "Gh0stus3r" 
} 
credentials = {
    "Facebook" : facebook

} 
if select == "2":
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
options = []
while int(len(creds)) -number !=0:
    cal = len(creds) - number
    number +=1
    options.append(cal)
    print (options)
number = 1
for cred in creds:
    print (f"{number}. {cred}")
    time.sleep(1)
    number += 1
attempts = 0
sel_cred = int(input (("Select credential for retrieval: ")))
while sel_cred not in options and attempts < 3:
    sel_cred = int(input (("Please Select credential from the list of available options: ")))
    attempts += 1
if attempts == 2:
    print ("Go back and try again")
    sys.exit()

## retrive

if select == "1":
    print ("Stored Login Credentials")
    attempts = 0
    sel_cred = ""
    options = []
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
    while sel_cred not in options and attempts < 3:
        sel_cred = int(input (("Please Select credential from the list of available options: ")))
        attempts += 1
    if attempts == 2:
        print ("Go back and try again")
        sys.exit()
    ## stored creds demo 
    facebook = {
    "Email": "chumara126@gmail.com",
    "UserName": "Martin",
    "Pass": "Gh0stus3r" 
    } 
    selected = creds[sel_cred-1]
    data = credentials[selected]
    main_data = credsbase[data]
    print (f"you selected : {selected}")
    print ("Rretriving credentials")
    for value, item in main_data.items() :
        print (item ,": ", value)



## delete stuff from dictionary


