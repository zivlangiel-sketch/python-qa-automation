import pytest
import requests
from api_helpers import TIMEOUT, get_cart_by_id, get_recipes_by_id


@pytest.fixture
def valid_coupon():
    return { "code": "SAVE20",
             "discount": 20,
             "active": True
            }
@pytest.fixture
def jsonplaceholder_base_url():
    return "https://jsonplaceholder.typicode.com"

@pytest.fixture
def dummyjson_base_url():
    return "https://dummyjson.com"

@pytest.fixture
def auth_headers(dummyjson_base_url):
    payload = {"username":"emilys", "password":"emilyspass"}
    response = requests.post(f"{dummyjson_base_url}/auth/login",json=payload,timeout=TIMEOUT)
    assert response.status_code == 200
    token = response.json()["accessToken"]
    return {"Authorization": f"Bearer {token}"}

@pytest.fixture
def current_user(dummyjson_base_url,auth_headers):
    response = requests.get(f"{dummyjson_base_url}/auth/me",headers=auth_headers,timeout=TIMEOUT)
    assert response.status_code == 200
    me = response.json()
    return me

@pytest.fixture
def cart_data(dummyjson_base_url):
    def fetch_cart(cart_id):
        response = get_cart_by_id(dummyjson_base_url, cart_id)
        assert response.status_code == 200
        return response.json()

    return fetch_cart

@pytest.fixture
def recipe_data(dummyjson_base_url):
    def fetch_recipe(recipe_id):
        response = get_recipes_by_id(dummyjson_base_url, recipe_id)
        assert response.status_code == 200
        return response.json()

    return fetch_recipe

