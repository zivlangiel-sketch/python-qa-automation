import requests
import pytest
import pprint

@pytest.mark.parametrize(
    "post_id, expected_id",[
        (1,1),
        (11,11),
        (21,21)
    ]
)
def test_get_user_posts(jsonplaceholder_base_url, post_id, expected_id):
    response = requests.get(f"{jsonplaceholder_base_url}/posts/{post_id}", timeout=10)
    assert response.status_code == 200
    post = response.json()
    assert "id" in post and post["id"] == expected_id
    assert "userId" in post and type(post["userId"]) == int
    assert "title" in post and type(post["title"]) == str
    assert post["title"].strip() != ""
    assert "body" in post and type(post["body"]) == str
    assert post["body"].strip() != ""

def test_post_not_found(jsonplaceholder_base_url):
    response = requests.get(f"{jsonplaceholder_base_url}/posts/9999", timeout=10)
    assert response.status_code == 404
    post = response.json()
    assert post == {}

@pytest.mark.parametrize(
    "payload",
    [
        {"title" : "first post", "body": "first", "userId": 1},
        {"title": "second post", "body": "second", "userId": 2},
        {"title": "third post", "body": "third", "userId": 3},

    ]
)
def test_create_post(jsonplaceholder_base_url, payload):

    request = requests.post(f"{jsonplaceholder_base_url}/posts", json=payload, timeout=10)
    assert request.status_code == 201
    created_post = request.json()
    assert payload["title"] == created_post["title"]
    assert payload["body"] == created_post["body"]
    assert payload["userId"] == created_post["userId"]
    assert "id" in created_post
    assert type(created_post["id"]) == int and created_post["id"] > 0

def test_create_post_missing_title(jsonplaceholder_base_url):
    payload = {"body": "first", "userId": 1}
    request = requests.post(f"{jsonplaceholder_base_url}/posts", json=payload, timeout=10)
    body = request.json()
    assert request.status_code == 201
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert "title" not in body
    assert "id" in body








