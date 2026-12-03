import requests

TIMEOUT = 10


def error_message(error_prefix, field, expected, actual):
    return (
        f"{error_prefix} | {field} mismatch. "
        f"Expected: {expected}, Actual: {actual}"
    )


def get_users(dummyjson_base_url, limit, skip=0):
    return requests.get(f"{dummyjson_base_url}/users",
                        params={"limit": limit, "skip": skip}, timeout=TIMEOUT)


def login(dummyjson_base_url, username, password):
    payload = {"username": username, "password": password}
    response = requests.post(f"{dummyjson_base_url}/auth/login", json=payload, timeout=TIMEOUT)
    return response


def get_user_by_id(dummyjson_base_url, user_id):
    return requests.get(f"{dummyjson_base_url}/users/{user_id}", timeout=TIMEOUT)


def get_authenticated_user(dummyjson_base_url, token):
    return requests.get(f"{dummyjson_base_url}/auth/me", headers={"Authorization": f"Bearer {token}"}, timeout=TIMEOUT)


def get_products(dummyjson_base_url, limit, skip=0):
    response = requests.get(f"{dummyjson_base_url}/products", params={"limit": limit, "skip": skip}, timeout=TIMEOUT)
    return response


def add_product(dummyjson_base_url, payload):
    return requests.post(f"{dummyjson_base_url}/products/add", json=payload, timeout=TIMEOUT)


def search_products(dummyjson_base_url, query):
    response = requests.get(f"{dummyjson_base_url}/products/search", params={"q": query}, timeout=TIMEOUT)
    return response


def validate_schema(data, required_fields):
    for field, expected_type in required_fields.items():
        assert field in data, f"Missing field: {field}"

        if isinstance(expected_type, tuple):
            valid_type = type(data[field]) in expected_type
        else:
            valid_type = type(data[field]) == expected_type

        assert valid_type, (
            f"Wrong field type for field: {field}. "
            f"Expected: {expected_type}. "
            f"Actual: {type(data[field])}")


def get_cart_by_id(dummyjson_base_url, cart_id):
    response = requests.get(f"{dummyjson_base_url}/carts/{cart_id}", timeout=TIMEOUT)
    return response


def get_recipes(dummyjson_base_url, limit=30):
    return requests.get(f"{dummyjson_base_url}/recipes", params={"limit": limit}, timeout=TIMEOUT)


def get_recipes_by_id(dummyjson_base_url, id):
    return requests.get(f"{dummyjson_base_url}/recipes/{id}", timeout=TIMEOUT)


def get_recipes_by_search(dummyjson_base_url, query):
    return requests.get(f"{dummyjson_base_url}/recipes/search", params={"q": query}, timeout=TIMEOUT)


def get_quotes(dummyjson_base_url, limit=30, skip=0):
    return requests.get(f"{dummyjson_base_url}/quotes", params={"limit": limit, "skip": skip}, timeout=TIMEOUT)


def get_all_quotes(dummyjson_base_url):
    response = get_quotes(dummyjson_base_url, 0, 0)
    assert response.status_code == 200
    response_body = response.json()
    return response_body["quotes"]


def get_quote_by_id(dummyjson_base_url, quote_id):
    return requests.get(f"{dummyjson_base_url}/quotes/{quote_id}", timeout=TIMEOUT)


def get_comments(dummyjson_base_url, limit=0, skip=0):
    return requests.get(f"{dummyjson_base_url}/comments", params={"limit": limit, "skip": skip}, timeout=TIMEOUT)


def get_all_comments(dummyjson_base_url):
    response = requests.get(
        f"{dummyjson_base_url}/comments",
        params={"limit": 0, "skip": 0}, timeout=TIMEOUT)
    assert response.status_code == 200

    body = response.json()
    assert len(body["comments"]) == body["total"]

    return body["comments"]


def get_comments_by_id(dummyjson_base_url, comment_id):
    return requests.get(f"{dummyjson_base_url}/comments/{comment_id}", timeout=TIMEOUT)


def get_comments_by_post_id(dummyjson_base_url, post_id):
    return requests.get(f"{dummyjson_base_url}/comments/post/{post_id}", timeout=TIMEOUT)
