#Running code
import functions
import sys

#functions.hash_pass("mart")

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

creds_base, credentials, creds = functions.first_check()
