"""
dynamic csv
"""

import csv

with open("dynamic.csv","a") as f:
    writer = csv.writer(f)

    writer.writerow(["ID", "NAME", "DEPARTMENT", "CITY"])
    for i in range(1,4):
        id = int(input("Enter your id :"))
        employee_name = input("Enter your name :")
        department_name = input("Enter your department :")
        city = input("Enter your city :")

        writer.writerow([id, employee_name, department_name, city])

print("successfully created !")
f.close()