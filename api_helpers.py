import requests

def get_users(dummyjson_base_url, limit, skip = 0):
    response = requests.get(f"{dummyjson_base_url}/users",params={"limit":limit,"skip":skip},timeout=10)
    assert response.status_code == 200
    response_json = response.json()
    users = response_json["users"]
    return users