import requests

url = "https://6b2657246a257f808130bdf4.mockapi.io/api/v1/employee"


data = {
    "name": "Manan",
    "age": 22,
    "city": "ahemdabad",
    "department": "IT",
    "contact": 8140756439,
    "salary": 89000,
  }

status = requests.put(url,json=data)
print(status.status_code)