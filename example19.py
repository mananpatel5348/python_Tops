num1 = int(input("enter number 1 : "))
num2 = int(input("enter number 2 : "))
num3 = int(input("enter number 3 : "))

if num1 > num2:
    if num1 > num3:
        print("number 1 is biggest number")
    else:
        print("number 3 is biggest number")
else:
    if num2 > num3:
        print("number 2 is biggest number")
    else:
        print("number 3 is biggest number")