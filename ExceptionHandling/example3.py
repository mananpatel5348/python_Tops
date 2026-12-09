l1 = ["python", "html", "css", "java", "ai"]

try:
    index = int(input("Enter index position :"))
    print(l1[index])
except IndexError:
    print("index out of range")
except ValueError:
    print("invalid input pls enter valid number")