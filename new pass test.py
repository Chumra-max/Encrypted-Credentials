## new pass test
import sys

pas ="1234"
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