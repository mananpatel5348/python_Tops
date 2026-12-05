# find out even and odd numbers

l1 = [12,21,34,43,56,65,67,76,89,98]

l2 = [(element, "Even")for element in l1 if element % 2 == 0]
print(l2)

l2 = [(element, "Even") if element % 2 == 0 else (element, "Odd") for element in l1]
print(l2)