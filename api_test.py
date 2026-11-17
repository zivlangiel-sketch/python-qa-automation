import requests

response = requests.get("https://jsonplaceholder.typicode.com/users/1")
user = response.json()
username = user.get("username")

print("-----------")
if response.status_code == 200:
    print(response.status_code,"Response Code:pass")
else:
    print("fail")
if isinstance(username, str) and username.strip() and username == "Bret":
    print("Name: passed")
else:
    print("Name: failed")

print("")
print(response.json())