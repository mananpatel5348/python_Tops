num1 = int(input("enter number 1 : "))
num2 = int(input("enter number 2 : "))
num3 = int(input("enter number 3 : "))

if num1 > num2:
    print("bigger number is num1")
elif num2 > num3:
    print("bigger number is num2")
elif num1 > num3:
    print("bigger number is num1")
else:
    print("bigger number is num3")