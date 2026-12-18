"""
re.findall() :

    it can check entire string
"""

import re

text = "my language is python programming language"

result = re.findall("language",text)
print(result)