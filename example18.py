"""
nested if statment :

    when we want to call multiple condition inside the another if statments
    its called nested if statment 

syntax:

if condition:
    statmrnt
    if condition:
        statment 
    else:
        statment 
else:
    if condition:
        statment
    else:
        statment
"""

db_email = "admin@gmail.com"
db_password = "123456"
db_username = "admin"

u_email = input("enter your email : ")
u_password = input("enter your password : ")

if u_email == db_email:
    if u_password == db_password:
        print(f"welcome to {db_username}")
    else:
        print("invalid password")
else:
    print("invalid email")