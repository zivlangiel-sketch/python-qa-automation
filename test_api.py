import pytest
import requests

def test_status_code():
    status_code = 200
    assert status_code == 200


def test_username():
    username = "Bret"
    assert username == "Bret"

def test_users_count():
    users = ["Dan", "Noa", "Amit", "Rotem"]
    assert len(users) == 4

def test_api_times():
    response_times = [120, 180, 250, 90]
    assert len(response_times) == 4

def test_user_api():
    url = "https://jsonplaceholder.typicode.com/users/1"
    response = requests.get(url)
    user = response.json()

    assert response.status_code == 200
    assert user.get("username") == "Bret"

def test_user_email():
    user = {"id": 1,
            "email": "test@example.com"
            }
    email = user.get("email")
    assert isinstance(email, str) and email.strip() != ""


@pytest.mark.parametrize("email", [
    "test@gmail.com",
    "   ",
    None,
    ""
])

def test_email(email):
    assert isinstance(email, str) and email.strip() != ""

response_times = [150, 300, 450]
@pytest.mark.parametrize("time", response_times)
def test_response_time(time):
    assert time <= 300
