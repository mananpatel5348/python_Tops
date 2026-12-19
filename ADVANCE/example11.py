"""
https://jsonplaceholder.typicode.com/posts

we have to install one depoendancy

# pip install req
"""

import requests

url = "https://jsonplaceholder.typicode.com/posts"

response = requests.get(url)

print(response.status_code)

"""
200 : successs
201 : create success
400 : bad req
401 : unautorization 
"""