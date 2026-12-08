"""
json : javascript object notation 

json which is represented by {} and []

json array and json object

json array : []
json object : {}
"""

import json

with open("jsonExample1.json","r") as f:
    data = json.load(f)

print(data)
print(data["name"])