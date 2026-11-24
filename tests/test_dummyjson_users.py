from asyncio import timeout
from types import NoneType

import pytest
import requests
from pprint import pprint

from api_helpers import get_users


def test_get_user(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users/1", timeout=10)
    assert response.status_code == 200
    user = response.json()
    for field in ["firstName","lastName","email"]:
        assert field in user
        assert type(user[field]) == str
        assert user[field].strip() != ""
    assert user["id"] == 1


def test_user_posts_relationship(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users/5",timeout=10)
    assert response.status_code == 200
    user = response.json()
    id = user["id"]
    print(id)

    posts_response = requests.get(f"{dummyjson_base_url}/users/{id}/posts",timeout=10)
    assert posts_response.status_code == 200
    posts = posts_response.json()
    user_posts = posts["posts"]
    assert type(user_posts) == list
    assert len(user_posts) > 0
    for post in user_posts:
        assert post["userId"] == id

def test_authenticated_user_data_consistency(dummyjson_base_url,current_user):
    user_id = current_user["id"]

    response = requests.get(f"{dummyjson_base_url}/users/{user_id}",timeout=10)
    assert response.status_code == 200
    user = response.json()
    req_fields = ["id", "username","email"]
    for field in req_fields:
        assert current_user[field] == user[field]
#משיכת רשימה של 5 משתמשים והדיקה של הראשון ברשימה
def test_user_list_details_consistency(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users?limit=5",timeout=10)
    assert response.status_code == 200
    response_body = response.json()
    users_list = response_body["users"]
    assert type(users_list) == list
    assert len(users_list) == 5
    first_user = users_list[0]
    first_user_id = first_user["id"]

    response = requests.get(f"{dummyjson_base_url}/users/{first_user_id}",timeout=10)
    assert response.status_code == 200
    user_response = response.json()
    req_fields = ["id", "firstName","lastName","email"]
    for field in req_fields:
        assert user_response[field] == first_user[field]

def test_all_users_list_details_consistency(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users",params={"limit":5},timeout=10)
    assert response.status_code == 200
    response_body = response.json()
    users_list = response_body["users"]
    assert type(users_list) == list
    assert len(users_list) == 5

    req_fields = ["id", "firstName", "lastName", "email"]
    for user in users_list:
        user_id = user["id"]
        response = requests.get(f"{dummyjson_base_url}/users/{user_id}",timeout=10)
        assert response.status_code == 200
        user_response = response.json()
        for field in req_fields:
            assert user_response[field] == user[field]

def test_users_pagination(dummyjson_base_url):
    response_no_page = requests.get(f"{dummyjson_base_url}/users",params={"limit":5,"skip":0},timeout=10)
    assert response_no_page.status_code == 200
    res_no_page_body = response_no_page.json()
    users_list = res_no_page_body["users"]
    assert len(users_list) == 5
    user_ids = []
    for users in users_list:
        user_ids.append(users["id"])

    response_with_page = requests.get(f"{dummyjson_base_url}/users",params={"limit":5,"skip":5},timeout=10)
    assert response_with_page.status_code == 200
    res_with_page_body = response_with_page.json()
    users_list_after_page = res_with_page_body["users"]
    assert len(users_list_after_page) == 5
    user_ids_after_page = []
    for users in users_list_after_page:
        user_ids_after_page.append(users["id"])

    for number in user_ids:
        assert number not in user_ids_after_page

def test_users_pagination_beyond_total(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users",timeout=10)
    assert response.status_code == 200
    response_body = response.json()
    total = response_body["total"]
    response2 = requests.get(f"{dummyjson_base_url}/users",params={"limit":5,"skip": total},timeout=10)
    assert response2.status_code == 200
    response2_body = response2.json()
    users = response2_body["users"]
    assert users == []


@pytest.mark.parametrize("limit, skip, expected",
    [
        (3,0,3),(5,5,5),(10,10,10),

    ]
)
def test_users_pagination_parametrized(dummyjson_base_url,limit,skip,expected):
    response = requests.get(f"{dummyjson_base_url}/users",params={"limit": limit, "skip": skip},timeout=10)
    assert response.status_code == 200
    response_json = response.json()
    users = response_json["users"]
    assert len(users) == expected
    assert response_json["limit"] == limit
    assert response_json["skip"] == skip

def test_users_data_validation(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users",params={"limit": 5, "skip": 0})
    assert response.status_code == 200
    response_body = response.json()
    users = response_body["users"]
    assert len(users) == 5
    for user in users:
        assert "id" in user
        assert type(user["id"]) == int
        assert "email" in user
        assert user["email"].strip() != ""

def test_users_age_validation(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users",params={"limit": 5, "skip": 0},timeout=10)
    assert response.status_code == 200
    response_json = response.json()
    users_list  = response_json["users"]
    assert len(users_list) == 5
    for user in users_list:
        assert "age" in user
        assert type(user["age"]) == int
        assert user["age"] > 0

def test_users_unique_ids(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users",params={"limit": 10, "skip": 0},timeout=10)
    assert response.status_code == 200
    response_json = response.json()
    user_list = response_json["users"]
    assert len(user_list) == 10
    seen_ids = []
    for user in user_list:
        assert "id" in user
        assert type(user["id"]) == int
        assert user["id"] not in seen_ids
        seen_ids.append(user["id"])
        pprint(seen_ids)

def test_users_unique_emails(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users",params={"limit": 10, "skip": 0},timeout=10)
    assert response.status_code == 200
    response_json = response.json()
    users_list = response_json["users"]
    assert len(users_list) == 10
    seen_emails = []
    for user in users_list:
        assert "email" in user
        assert type(user["email"]) == str
        assert user["email"].strip() != ""
        assert user["email"] not in seen_emails
        seen_emails.append(user["email"])

def test_users_address_validation(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users", params={"limit": 5, "skip": 0}, timeout=10)
    assert response.status_code == 200
    response_json = response.json()
    users_list = response_json["users"]
    assert len(users_list) == 5
    for user in users_list:
        assert "address" in user
        assert type(user["address"]) == dict
        address = user["address"]
        assert "city" in address
        assert type(address["city"]) == str
        assert address["city"].strip() != ""
        pprint(address["city"])

def test_users_coordinates_validation(dummyjson_base_url):
    response = requests.get(f"{dummyjson_base_url}/users", params={"limit": 5, "skip": 0}, timeout=10)
    assert response.status_code == 200
    response_json = response.json()
    users_list = response_json["users"]
    assert len(users_list) == 5
    for user in users_list:
        assert "address" in user
        assert type(user["address"]) == dict
        address = user["address"]
        assert "coordinates" in address
        coordinates = address["coordinates"]
        assert "lat" in coordinates
        assert "lng" in coordinates
        assert isinstance(coordinates["lat"],(int, float))
        assert isinstance(coordinates["lng"],(int, float))
        assert -90 <= coordinates["lat"] <= 90
        assert -180 <= coordinates["lng"] <= 180


def are_coordinates_valid(coordinates):
    if "lat" not in coordinates or "lng" not in coordinates:
        return False
    if type(coordinates["lat"]) not in (int,float) or type(coordinates["lng"]) not in (int,float):
        return False
    lat = coordinates["lat"]
    lng = coordinates["lng"]
    if lat > 90 or lat < -90:
        return False
    if lng >180 or lng < -180:
        return False
    return True

@pytest.mark.parametrize("coordinates, expected",
    [
        ({"lat":30,"lng":40},True),
        ({"lat": 90, "lng": 180}, True),
        ({"lat": -90, "lng": -180}, True),
        ({"lat": 150, "lng": 40}, False),
        ({"lat": "ff", "lng": 40}, False),
        ({"lat": 30, "lng": True}, False),
        ({"lng": 180}, False),
({"lat": 30}, False),
({"lat": None, "lng": 180}, False),
({"lat": 90.1, "lng": 180}, False),
({"lat": 30, "lng": 180.1}, False),
    ]
)
def test_are_coordinates_valid(coordinates,expected):
    actual = are_coordinates_valid(coordinates)
    assert actual == expected

def test_users_schema(dummyjson_base_url):
    users = get_users(dummyjson_base_url,5)
    assert len(users) == 5
    required_address_fields = {"city": str, "state": str, "postalCode": str, "coordinates": dict}
    required_fields = {"id": int, "firstName": str,"lastName": str,"email": str, "age": int,"address": dict,"height": (int,float)}
    for user in users:
        for field, expected_type in required_fields.items():
            assert field in user, f"missing field: {field}"
            assert isinstance(user[field],expected_type), f"Wrong field type for field : {field}. expected: {expected_type}"
        address = user["address"]
        for field , expected_type in required_address_fields.items():
            assert field in address, f"missing field: {field}"
            assert isinstance(address[field], expected_type), f"Wrong field type for field : {field}. expected: {expected_type}"



























