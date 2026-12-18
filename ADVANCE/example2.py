"""
search and match both return same kind of outputs but search check entire string and 
match check first index position
"""

import re

text = "my name is manan patel"

result = re.match("manan",text)
print(result)

result = re.search("manan",text)
print(result)