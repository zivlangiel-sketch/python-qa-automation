
import pytest
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_todos(todo_id):
    url = f"{BASE_URL}/todos/{todo_id}"
    response = requests.get(url, timeout=10)
    return response

@pytest.mark.parametrize("todo_id, expected_response_code",[
    (1,200),
    (4, 200),
    (10, 200)], ids= ["todo_1", "todo_4","todo_10"] )

def test_get_todos(todo_id, expected_response_code):
    response = get_todos(todo_id)
    assert response.status_code == expected_response_code
    response_body = response.json()
    assert isinstance(response_body, dict)
    response_fields = ["userId","id","title","completed"]
    for field in response_fields:
        assert field in response_body
    assert response_body["id"] == todo_id
    assert response_body["userId"] > 0
    assert isinstance(response_body["title"], str)
    assert len(response_body["title"]) >0
    assert isinstance(response_body["completed"], bool)

def test_get_todos_404():
    response = get_todos(999999)
    assert response.status_code == 404

