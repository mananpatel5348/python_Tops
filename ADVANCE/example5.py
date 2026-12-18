import re

records = "cat mat rat jet fat"

result = re.findall(".at",records)
print(result)