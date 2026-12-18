"""
REGULAR EXPRESSEION :-

    whenever we want to perform serching , filtering kind operation on string we can 
    use regular expression

    in python we have re module 

    using os re module we can perform regular expression like search, match and many more.
"""

import re

text = "python is most popular programming language"

result = re.search("python",text)
print(result)

result = re.search("programming",text)
print(result)

print(result.start())
print(result.end())

print(result.group())