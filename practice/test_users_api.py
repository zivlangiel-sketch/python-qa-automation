import pytest
import requests


@pytest.mark.parametrize("user_id, expected_status",[(1, 200),(9999,404)])

def test_user_api(user_id, expected_status):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url)
    user = response.json()
    code = response.status_code
    print("User ID:", user_id, "Actual status:", code)
    print(user)
    assert code == expected_status
    if code == 200:
        assert user.get("username") == "Bret"
        assert user["id"] == user_id

