from pickle import FALSE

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


@pytest.mark.parametrize("email, expected", [
    ("test@gmail.com", True),
    ("  ", False),
    (None, False),
    ("", False)
])
def test_email(email, expected):
    actual = isinstance(email, str) and email.strip() != ""
    assert actual == expected


@pytest.mark.parametrize("response_time, expected", [
    (100, True),
    (200, True),
    (300, True),
    (301, False),
    (1000, False),
    ("200", False),
    (None, False)

])
def test_response_time(response_time,expected):
    actual = isinstance(response_time, int) and response_time <= 300
    assert actual == expected, f"Response time: {response_time}. Expected: {expected}, Actual: {actual}"

