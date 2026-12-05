"""
elif statment : for multiple conditions 

    syntax :

        if condition:
            statment
        elif condition:
            statment
        else condition:
            statment 

"""

num = int(input("enter a number : "))

if num >= 20 and num <= 30:
    print("number between 20 to 30")
elif num >=31 and num <= 40:
    print("number between 30 to 40")
else:
    print("number is out of range")