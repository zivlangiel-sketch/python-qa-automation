import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)
user = response.json()

assert response.status_code == 200

assert user["username"] == "Bret"