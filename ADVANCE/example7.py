import re
data = "ram is 12 years old , riya is 26 years old"

result = re.search(r"\d+",data)
print(result)

result = re.findall(r"\d+",data)
print(result)