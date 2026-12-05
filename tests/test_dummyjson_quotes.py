import pytest

from api_helpers import validate_schema, get_quotes, get_quote_by_id, get_all_quotes

REQUIRED_QUOTES_CATALOG_FIELDS = {
    "quotes": list,
    "total": int,
    "skip": int,
    "limit": int}

REQUIRED_QUOTES_FIELDS = {
    "id": int ,
    "quote": str,
    "author": str}

def test_get_all_quotes(dummyjson_base_url):
    response = get_quotes(dummyjson_base_url,limit=0)
    assert response.status_code == 200
    response_body = response.json()
    validate_schema(response_body, REQUIRED_QUOTES_CATALOG_FIELDS)
    quotes_list = response_body["quotes"]
    assert len(quotes_list) > 0
    ids = []
    for quote in quotes_list:
        validate_schema(quote, REQUIRED_QUOTES_FIELDS)
        assert quote["id"] > 0
        assert quote["quote"].strip() != ""
        assert quote["author"].strip() != ""
        ids.append(quote["id"])

    assert len(quotes_list) == response_body["total"]
    assert len(ids) == len(set(ids))

@pytest.mark.parametrize("id",[
      1,5,10])
def test_get_quote_by_id(dummyjson_base_url,id):
    response = get_quote_by_id(dummyjson_base_url,quote_id=id)
    assert response.status_code == 200
    response_body = response.json()
    validate_schema(response_body, REQUIRED_QUOTES_FIELDS)
    assert response_body["id"] == id
    assert response_body["quote"].strip() != ""
    assert response_body["author"].strip() != ""

@pytest.mark.parametrize("id",[
      999999,0,-1])
def test_get_quote_invalid_id(dummyjson_base_url,id):
    response = get_quote_by_id(dummyjson_base_url,quote_id=id)
    assert response.status_code == 404

@pytest.mark.parametrize("limit, skip, expected_quotes", [
    (5, 0, 5),
    (10, 5, 10),
    (20, 10, 20)
])
def test_quotes_pagination(dummyjson_base_url, limit, skip, expected_quotes):
    all_quotes = get_all_quotes(dummyjson_base_url)

    all_ids = []
    for quote in all_quotes:
        all_ids.append(quote["id"])

    response = get_quotes(dummyjson_base_url, limit=limit, skip=skip)
    assert response.status_code == 200
    response_body = response.json()

    assert response_body["limit"] == limit
    assert response_body["skip"] == skip
    assert response_body["total"] == len(all_quotes)
    assert len(response_body["quotes"]) == expected_quotes

    page_ids = []
    for quote in response_body["quotes"]:
        page_ids.append(quote["id"])

    expected_ids = all_ids[skip:skip + limit]

    assert page_ids == expected_ids

def test_quotes_last_page(dummyjson_base_url):
    all_quotes = get_all_quotes(dummyjson_base_url)
    assert len(all_quotes) >= 2
    limit = 5
    skip = len(all_quotes) - 2
    response = get_quotes(dummyjson_base_url, limit=limit, skip=skip)
    assert response.status_code == 200
    data = response.json()
    assert data["total"] == len(all_quotes)
    assert data["skip"] == skip
    assert len(data["quotes"]) == 2
    assert data["quotes"] == all_quotes[-2:]


def test_quotes_pagination_no_overlap(dummyjson_base_url):
    response_1 = get_quotes(dummyjson_base_url,limit=5,skip=0)
    response_2 = get_quotes(dummyjson_base_url,limit=5,skip=5)
    assert response_1.status_code == 200
    assert response_2.status_code == 200
    quotes_1 = response_1.json()["quotes"]
    quotes_2 = response_2.json()["quotes"]
    assert len(quotes_1) == 5
    assert len(quotes_2) == 5
    ids_1,ids_2 = [],[]
    for quote in quotes_1:
        ids_1.append(quote["id"])
    for quote in quotes_2:
        ids_2.append(quote["id"])
    overlap = set(ids_1).intersection(set(ids_2))
    assert len(overlap) == 0









