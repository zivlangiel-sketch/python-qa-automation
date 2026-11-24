import requests
import pytest
from api_helpers import get_users
from api_helpers import get_user_by_id
from pprint import pprint

@pytest.mark.parametrize("limit",
    [3,5,10,16,35,99]
)
def test_users_age_with_helper(dummyjson_base_url,limit):
    users = get_users(dummyjson_base_url, limit,skip=0)
    assert len(users) == limit
    for user in users:
        assert "age" in user
        assert type(user["age"]) == int
        assert user["age"] > 0


def test_users_pages_with_helper(dummyjson_base_url):
    first_page = get_users(dummyjson_base_url,limit=5,skip=0)
    second_page = get_users(dummyjson_base_url,limit=5,skip=5)
    assert len(first_page)== 5
    assert len(second_page)== 5
    first_page_ids = []
    second_page_ids = []
    for user in first_page:
        first_page_ids.append(user["id"])
    for user in second_page:
        second_page_ids.append(user["id"])
    for id in first_page_ids:
        assert id not in second_page_ids
    ######OR###################
    assert set(first_page_ids) & set(second_page_ids) == set()

def test_users_personal_details(dummyjson_base_url):
    users = get_users(dummyjson_base_url,8)
    assert len(users) == 8
    for user in users:
        assert "firstName" in user
        assert type(user["firstName"]) == str and user["firstName"].strip() != ""
        assert "email" in user
        assert "@" in user["email"]

def test_users_details_consistency(dummyjson_base_url):
    users = get_users(dummyjson_base_url,3)
    for user in users:
        user_id = user["id"]

        response = get_user_by_id(dummyjson_base_url,user_id)
        assert response.status_code == 200
        user_details = response.json()
        assert user["id"] == user_details["id"]
        assert user["firstName"] == user_details["firstName"]
        assert user["email"] == user_details["email"]





