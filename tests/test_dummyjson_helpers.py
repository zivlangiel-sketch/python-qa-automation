import pytest

from api_helpers import get_users, get_user_by_id


@pytest.mark.parametrize("limit", [3, 5, 10, 16, 35, 99])
def test_users_age_is_valid_per_page(dummyjson_base_url, limit):
    response = get_users(dummyjson_base_url, limit, skip=0)
    assert response.status_code == 200

    users = response.json()["users"]
    assert len(users) == limit

    for user in users:
        assert "age" in user
        assert type(user["age"]) == int
        assert user["age"] > 0


def test_users_pagination_returns_requested_page(dummyjson_base_url):
    first_response = get_users(dummyjson_base_url, limit=5, skip=0)
    second_response = get_users(dummyjson_base_url, limit=5, skip=5)

    assert first_response.status_code == 200
    assert second_response.status_code == 200

    first_page = first_response.json()["users"]
    second_page = second_response.json()["users"]

    assert len(first_page) == 5
    assert len(second_page) == 5

    first_page_ids = {user["id"] for user in first_page}
    second_page_ids = {user["id"] for user in second_page}

    assert len(first_page_ids) == 5
    assert len(second_page_ids) == 5

    assert first_page_ids.isdisjoint(second_page_ids), (
        "Duplicate user IDs found across pages"
    )


def test_users_personal_details(dummyjson_base_url):
    response = get_users(dummyjson_base_url, 8)
    assert response.status_code == 200

    users = response.json()["users"]
    assert len(users) == 8

    for user in users:
        assert "firstName" in user
        assert type(user["firstName"]) == str
        assert user["firstName"].strip() != ""

        assert "email" in user
        assert type(user["email"]) == str
        assert "@" in user["email"]


def test_users_details_consistency(dummyjson_base_url):
    response = get_users(dummyjson_base_url, 3)
    assert response.status_code == 200

    users = response.json()["users"]
    assert len(users) == 3

    for user in users:
        user_id = user["id"]

        response = get_user_by_id(dummyjson_base_url, user_id)
        assert response.status_code == 200

        user_details = response.json()

        assert user["id"] == user_details["id"]
        assert user["firstName"] == user_details["firstName"]
        assert user["email"] == user_details["email"]