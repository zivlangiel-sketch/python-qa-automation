import requests
import pytest
import api_helpers
from api_helpers import login, get_authenticated_user, get_products, validate_schema, search_products

def test_products_search(dummyjson_base_url):
    query = "phone"
    response = search_products(dummyjson_base_url,query=query)
    assert response.status_code == 200
    response_body = response.json()
    products = response_body["products"]
    assert len(products) > 0
    required_product_fields = {"id": int,"title": str,"description": str}
    ids = []
    for product in products:
        validate_schema(product, required_product_fields)
        assert query.lower() in product["title"].lower() or query.lower() in product["description"].lower(), f"missing {query} in product id : {product["id"]}"
        ids.append(product["id"])
    assert len(ids) == len(set(ids)), "Duplicate IDs found"




def test_products_validation(dummyjson_base_url):
    response = get_products(dummyjson_base_url,limit=5)
    assert response.status_code == 200
    response_body = response.json()
    products = response_body["products"]
    assert len(products) == 5
    required_product_fields = {
        "id": int,
        "title": str,
        "description": str,
        "category": str,
        "price": (int, float),
        "rating": (int, float),
        "stock": int,
        "dimensions": dict,
        "images": list
    }
    required_dimensions_fields = {
        "width": (int, float),
        "height": (int, float),
        "depth": (int, float)
    }
    ids = []
    for product in products:
        validate_schema(product, required_product_fields)
        dimensions = product["dimensions"]
        assert product["price"] > 0, f"price issue. returned price is: {product["price"]}"
        assert  0 <= product["rating"] <= 5, f"rating {product["rating"]} invalid"
        assert product["stock"] >= 0, f"stock can't be : {product["stock"]}"
        assert product["title"] != "", f"title {product["title"]} is empty"
        assert len(product["images"]) > 0, f"images cant be empty"
        ids.append(product["id"])
        validate_schema(dimensions, required_dimensions_fields)
    assert len(ids) == len(set(ids)), "Duplicate IDs found"
