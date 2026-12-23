import requests

url = "https://6b2657246a257f808130bdf4.mockapi.io/api/v1/employee"

response = requests.get(url)

if response.status_code == 200:
    records = response.json()
    for user in response:
        print("--------------------")
        print(user)