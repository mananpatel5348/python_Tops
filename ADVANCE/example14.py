import requests

url = "https://jsonplaceholder.typicode.com/posts"

posts = requests.get(url)

if posts.status_code == 200:
    data = posts.json()
    for record in data:
        print("----------------")
        print(f"title : {record["title"]}")