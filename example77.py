for row in range(1,6):
    for cloumn in range(1,row + 1):
        print(" * ",end=" ")
    print()

print("----------------------------------------")

for row in range(1,6):
    for column in range(1,row + 1):
        print(row,end=" ")
    print()

print("-----------------------------------")

for row in range(1,6):
    for column in range(1,row + 1):
        print(column,end=" ")
    print()