import pytest
import requests

@pytest.mark.parametrize(
    "user_id, expected_id",
    [
        (1,1),
        (2,2),
        (3,3)
    ]
)
def test_get_users(base_url,user_id,expected_id):
    response = requests.get(f"{base_url}/users/{user_id}", timeout=10)

    assert response.status_code == 200
    user = response.json()
    assert user["id"] == expected_id
    assert "username" in user
    assert type(user["username"]) == str
    assert user["username"].strip() != ""

def test_404(base_url):
    response = requests.get(f"{base_url}/users/9999", timeout=10)
    assert response.status_code == 404
    assert response.json() == {}
