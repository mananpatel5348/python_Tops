"""
json file write
"""

import json

data = {
    "name" : "manan",
    "age" : 22,
    "score" : 89,
    "city" : "palanpur"
}

print(data)

with open("jsonExample1.json","a") as f:
    json.dump(data,f,indent=4)

print("successfully file created !")
f.close()