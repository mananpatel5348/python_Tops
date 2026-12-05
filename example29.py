status = True
while status:
    number = int(input("Enter a number : "))

    choice = input("do you want to continue ? press y for yes and press n for no : ")

    if choice == "n":
        status = False
    elif choice == "y":
        status = True
    else:
        status = False
        print("Invalid choice")