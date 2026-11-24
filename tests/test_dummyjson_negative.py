import requests
import pytest
from pprint import pprint
from api_helpers import login, get_authenticated_user


def test_get_nonexisting_user(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users/999999",timeout=10)
    assert response.status_code == 404
    response_body = response.json()
    assert "message" in response_body
    assert type(response_body["message"]) == str and response_body["message"].strip() != ""

def test_user_response_structure_debug(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users/1",timeout=10)
    assert response.status_code == 200
    data = response.json()
    pprint(data)
    user_id = data["user"]["id"]
    assert user_id == 1

@pytest.mark.parametrize("password,expected_message",
    [
        ("wrong_password_123","Invalid credentials"),
        ("123456","Invalid credentials"),
        ("invalid_pass","Invalid credentials"),
        ("","Username and password required"),
        (None,"Username and password required")

    ]
)
def test_login_wrong_password(dummyjson_base_url,password,expected_message):
    actual= login(dummyjson_base_url,username="emilys",password=password)
    assert actual.status_code == 400
    body = actual.json()
    assert "accessToken" not in body
    assert "refreshToken" not in body
    assert "message" in body
    assert type(body["message"]) == str
    assert body["message"] == expected_message

@pytest.mark.parametrize("token, expected_code, expected_message",
                         [
                             ("token",401, "Invalid/Expired Token!"),
                             ("",401, "Invalid/Expired Token!"),
                         ])
def test_invalid_access_token(dummyjson_base_url, token,expected_code, expected_message):
    actual_response = get_authenticated_user(dummyjson_base_url, token)
    assert actual_response.status_code == expected_code, f"the actual code: {actual.status_code} is different from the expected one: {expected_code}"
    actual_body = actual_response.json()
    assert actual_body["message"] == expected_message
    forbidden_fields = ["id", "username", "email", "firstName", "lastName"]
    for field in forbidden_fields:
        assert field not in actual_body, f"the forbidden field: {field} is in the response"



