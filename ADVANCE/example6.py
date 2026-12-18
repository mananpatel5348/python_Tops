import re

data = " language is python programming"

result = re.findall("^language",data)
print(result)