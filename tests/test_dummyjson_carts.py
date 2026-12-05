import pytest

from api_helpers import get_cart_by_id
from api_helpers import validate_schema


def test_get_cart_by_id(dummyjson_base_url):
    cart_id = 1
    response = get_cart_by_id(dummyjson_base_url, cart_id)
    assert response.status_code == 200
    response_body = response.json()
    assert response_body["id"] == cart_id


def test_cart_schema(cart_data):
    cart = cart_data(1)
    required_carts_fields = {"id": int,
                             "products": list,
                             "total": (int, float),
                             "discountedTotal": (int, float),
                             "userId": int, "totalProducts": int, "totalQuantity": int}
    validate_schema(cart, required_carts_fields)
    required_product_fields = {
        "id": int,
        "title": str,
        "price": (int, float),
        "quantity": int,
        "total": (int, float),
        "discountPercentage": (int, float),
        "discountedTotal": (int, float),
        "thumbnail": str}
    products = cart["products"]
    for product in products:
        validate_schema(product, required_product_fields)


def test_cart_product_validation(cart_data):
    cart = cart_data(1)
    products = cart["products"]
    assert len(products) > 0
    ids = []
    for product in products:
        error_prefix = f"Product ID {product['id']}"
        assert product["price"] > 0, f"{error_prefix} : invalid price"
        assert product["quantity"] > 0, f"{error_prefix} : invalid quantity"
        assert 0 <= product["discountPercentage"] <= 100, f"{error_prefix} : invalid discountPercentage"
        assert product["title"].strip() != "", f"{error_prefix} : invalid title"
        ids.append(product["id"])
    assert len(ids) == len(set(ids)), f"Multiple id's found"


def test_cart_product_calculations(cart_data):
    cart = cart_data(1)
    products = cart["products"]
    for product in products:
        error_prefix = f"Product ID {product['id']}"
        expected_total = product["price"] * product["quantity"]
        discount_amount = expected_total * product["discountPercentage"] / 100
        expected_discounted_total = round(expected_total - discount_amount, 2)
        assert product["total"] == pytest.approx(expected_total,
                                                 abs=0.001), f"{error_prefix} total mismatch. expected {expected_total} but got {product["total"]}"
        assert product["discountedTotal"] == pytest.approx(expected_discounted_total,
                                                           abs=0.001), f"{error_prefix} mismatch. expected {expected_discounted_total} but got {product["discountedTotal"]}"


def test_cart_totals(cart_data):
    cart = cart_data(1)
    products = cart["products"]
    assert cart["totalProducts"] == len(
        products), f"totalProducts value: {cart["totalProducts"]} doesn't match actual value: {len(products)}"
    expected_total_quantity = 0
    expected_total = 0
    expected_discounted_total = 0
    for product in products:
        expected_total_quantity += product["quantity"]
        expected_total += product["total"]
        expected_discounted_total += product["discountedTotal"]
    assert cart[
               "totalQuantity"] == expected_total_quantity, f"total quantity: {cart["totalQuantity"]} doesn't match the expected quantity: {expected_total_quantity}"
    assert cart["total"] == pytest.approx(expected_total,
                                          abs=0.001), f"total:{cart["total"]} doesn't match the expected total: {expected_total}"
    assert cart["discountedTotal"] == pytest.approx(expected_discounted_total,
                                                    abs=0.001), f"total:{cart["discountedTotal"]} doesn't match the expected total: {expected_discounted_total}"


def test_cart_not_found(dummyjson_base_url):
    cart_id = 9999999
    response = get_cart_by_id(dummyjson_base_url, cart_id)
    assert response.status_code == 404, f"expected response code:404. actual one: {response.status_code} "
    response_body = response.json()
    assert "message" in response_body, f"missing 'message' field"
    assert isinstance(response_body["message"], str), f"wrong field type for field:{response_body["message"]}"
    assert str(cart_id) in response_body["message"], f"cart id missing from message"
    assert "not found" in response_body["message"], f"'not found' string missing from message"
