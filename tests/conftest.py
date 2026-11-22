import pytest

@pytest.fixture
def valid_coupon():
    return { "code": "SAVE20",
             "discount": 20,
             "active": True
            }
@pytest.fixture
def base_url():
    return "https://jsonplaceholder.typicode.com"