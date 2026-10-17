# set new pass
import time
import sys

pas = ""
if pas == "":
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