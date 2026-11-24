import requests
import pytest
import api_helpers
from api_helpers import login, get_authenticated_user


def test_authenticated_user_flow(dummyjson_base_url):
    first_response =login(dummyjson_base_url,username="emilys",password="emilyspass")
    assert first_response.status_code == 200
    body = first_response.json()
    assert "accessToken" in body and body["accessToken"] != ""
    token = body["accessToken"]
    second_response = get_authenticated_user(dummyjson_base_url,token)
    assert second_response.status_code == 200
    second_body = second_response.json()
    assert body["id"] == second_body["id"]
    assert body["username"] == second_body["username"]


