f = open("demofile.txt","a")

status = True
while status:
    subject = input("Enter your subject name :")
    f.write("\n " +subject)
    choice = input("do you want to add another subject press y for yes and press n for no :")
    if choice == "y":
        status = True
    else:
        status = False

f.close()