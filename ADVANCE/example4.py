import re

data = "hrllo everyone my contact number is 1234567890"

Result = re.findall("[0-9]+",data)
print(Result)