import pytest

from api_helpers import add_product


@pytest.mark.parametrize("payload",
    [
        {"price":100}
    ]
)
def test_add_product_without_title_is_accepted(dummyjson_base_url, payload):
    """DummyJSON simulates creation without validating required fields."""
    response = add_product(dummyjson_base_url, payload)
    assert response.status_code == 201
    body = response.json()
    assert "id" in body
    assert body["price"] == payload["price"]
    assert "title" not in body
