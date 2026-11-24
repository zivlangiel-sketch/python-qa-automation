import pytest
import requests

@pytest.mark.parametrize("payload",
    [
        {"price":100}
    ]
)
def test_create_product_without_title(dummyjson_base_url,payload):
    response = requests.post(f"{dummyjson_base_url}/products/add",payload,timeout=10)
    print(response.status_code)
    print(response.json())