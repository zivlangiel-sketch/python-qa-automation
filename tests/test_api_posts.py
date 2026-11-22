import requests
import pytest

@pytest.mark.parametrize(
    "post_id, expected_id",[
        (1,1),
        (11,11),
        (21,21)
    ]
)
def test_get_user_posts(base_url,post_id,expected_id):
    response = requests.get(f"{base_url}/posts/{post_id}", timeout=10)
    assert response.status_code == 200
    post = response.json()
    assert "id" in post and post["id"] == expected_id
    assert "userId" in post and type(post["userId"]) == int
    assert "title" in post and type(post["title"]) == str
    assert post["title"].strip() != ""
    assert "body" in post and type(post["body"]) == str
    assert post["body"].strip() != ""

def test_post_not_found(base_url):
    response = requests.get(f"{base_url}/posts/9999", timeout=10)
    assert response.status_code == 404
    post = response.json()
    assert post == {}





