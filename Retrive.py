## Rebuilding retrive features with stored demo data sets 
## will later rebuild whole options selection 
import time     
import sys

creds = ["Facebook","Instagram","Whatsapp","Google"] ## sub this out with actual options 

number = 0
select = "1"
if select == "1":
    print ("Stored Login Credentials")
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
    ## stored creds demo 
    facebook = {
    "Email": "chumara126@gmail.com",
    "UserName": "Martin",
    "Pass": "Gh0stus3r" 
    } 
    credentials = {
        "Facebook" : facebook

    } 
    selected = creds[sel_cred-1]
    data = credentials[selected]
    print (f"you selected : {selected}")
    print ("Rretriving credentials")
    for value, item in data.items() :
        print (item ,": ", value)

    

    

















