import requests

url = "https://jsonplaceholder.typicode.com/users"

data = requests.get(url)

if data.status_code == 200:
    response = data.json()
    for user in response:
        print("-----------------")
        print(f"name : {user ["name"]}")
        print(f"city : {user["address"]["city"]}")
        print(f"lng : {user["address"]["geo"]["lng"]}")
        print(f"website name : {user["website"]}")