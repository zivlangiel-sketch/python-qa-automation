import requests
import pytest

@pytest.mark.parametrize("payload",
    [
        {"username":"emilys","password":"wrong_password_123"}
    ]
)
def test_login_invalid_password(dummyjson_base_url, payload):
    response = requests.post(f"{dummyjson_base_url}/auth/login",json=payload,timeout=10)
    response_body = response.json()
    assert response.status_code == 400
    assert "message" in response_body
    assert response_body["message"] == "Invalid credentials"

@pytest.mark.parametrize("payload",
    [
        {"username": "emilys","password": "emilyspass"}
    ]
)
def test_login_success(dummyjson_base_url,payload):
    response = requests.post(f"{dummyjson_base_url}/auth/login",json=payload,timeout=10)
    assert response.status_code == 200
    response_body = response.json()
    assert "username" in response_body and response_body["username"] == "emilys"
    assert "accessToken" in response_body and type(response_body["accessToken"]) == str
    assert response_body["accessToken"].strip() != ""

    token = response_body["accessToken"]
    headers = {"Authorization": f"Bearer {token}"}
    response_after_validation = requests.get(f"{dummyjson_base_url}/auth/me",headers=headers,timeout=10)
    assert response_after_validation.status_code == 200
    response_after_validation_body = response_after_validation.json()
    assert response_after_validation_body["username"] == payload["username"]


def test_get_auth_me_without_token(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/auth/me",timeout=10)
    assert response.status_code == 401

def test_get_auth_me_invalid_token(dummyjson_base_url):
    headers = {"Authorization": "Bearer invalid_token_123"}
    response = requests.get(f"{dummyjson_base_url}/auth/me", headers=headers, timeout=10)
    print(response.status_code)
    print(response.json())
#################NOW INSTEAD OF MULTIPLE FUNCTIONS - ONE FUNCTION WITH PARAMETERS##############################################
@pytest.mark.parametrize(
    "headers,expected_status,expected_message",
    [
        ({}, 401,"Access Token is required" ),
        ({"Authorization": "Bearer invalid_token_123"}, 401, "Invalid/Expired Token!")
    ]
)

def test_auth_unauthorized(dummyjson_base_url,headers,expected_status,expected_message):
    response = requests.get(f"{dummyjson_base_url}/auth/me", headers=headers,timeout=10)
    assert response.status_code == expected_status
    response_body = response.json()
    assert "message" in response_body
    assert response_body["message"] == expected_message

def test_get_me_with_fixture(dummyjson_base_url,auth_headers):
    response = requests.get(f"{dummyjson_base_url}/auth/me", headers=auth_headers,timeout=10)
    assert response.status_code == 200
    response_body = response.json()
    assert "username" in response_body and response_body["username"] == "emilys"

def test_get_me_email_with_fixture(current_user):
    assert "email" in current_user
    assert type(current_user["email"]) == str
    assert current_user["email"].strip() != ""









