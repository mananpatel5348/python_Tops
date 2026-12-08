"""
csv : comma seprated values
"""

import csv

data = [
    ["ID", "NAME", "SUBJECT", "SCORE", "CITY"],
    [1,"MANAN", "PYTHON", 89, "PALANPUR"],
    [2, "RIYA", "PYTHON", 88, "MUMBAI"]
]

with open("mycsv.csv","a") as f:
    writer = csv.writer(f)
    writer.writerows(data)

print("sussesfully file created !")
f.close()