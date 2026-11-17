import pytest
import requests
from pprint import pprint

BASE_URL = "https://jsonplaceholder.typicode.com"

def get_albums(user_id):
    url = f"{BASE_URL}/albums?userId={user_id}"
    response = requests.get(url, timeout=10)
    return response

pprint(get_albums(1).json())

@pytest.mark.parametrize("user_id, expected_http", [
(1,200),
(2,200),
(3,200)
], ids= ["user_1","user_2","user_3"])

def test_get_albums(user_id,expected_http):
    response = get_albums(user_id)
    assert response.status_code == expected_http
    response_body = response.json()
    assert isinstance(response_body, list)
    assert len(response_body) > 0
    # התגובה היא רשימה של מילונים ולכן צריך עכשיו שתי לולאות
    # הלולאה החיצונית עוברת על כל מילון (אלבום) ברשימה.
    # הלולאה הפנימית עוברת על שמות שדות החובה
    # ובודקת שכל שדה קיים במילון הנוכחי.
    response_fields = ["id","title","userId"]
    for album in response_body:#לולאה ראשונה - עוברת על הרשימה
        assert isinstance(album, dict)
        for field in response_fields:#לולאה שניה
            assert field in album
        assert album["userId"]== user_id
        assert isinstance(album["id"], int) and album["id"] > 0
        assert isinstance(album["title"], str) and album["title"].strip() != ""

def test_negative():
    response = get_albums(999999)
    assert response.status_code == 200
    assert response.json() == []





