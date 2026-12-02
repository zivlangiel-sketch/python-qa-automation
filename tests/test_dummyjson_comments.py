import pytest
import requests
from api_helpers import get_comments, get_comments_by_id, validate_schema, get_comments_by_post_id, get_all_comments

REQUIRED_COMMENTS_CATALOG_FIELDS = {
    "comments": list,
    "total": int,
    "skip": int,
    "limit": int}
REQUIRED_COMMENTS_FIELDS = {
    "id": int,
    "body": str,
    "postId": int,
    "likes": int,
    "user": dict}
REQUIRED_COMMENT_USER_FIELDS = {
    "id": int,
    "username": str,
    "fullName": str
}


def validate_comment_data(comment):
    validate_schema(comment, REQUIRED_COMMENTS_FIELDS)
    validate_schema(comment["user"], REQUIRED_COMMENT_USER_FIELDS)
    assert comment["id"] > 0
    assert comment["body"].strip() != ""
    assert comment["postId"] > 0
    assert comment["likes"] >= 0
    assert comment["user"]["id"] > 0
    assert comment["user"]["username"].strip() != ""
    assert comment["user"]["fullName"].strip() != ""


def test_get_all_comments(dummyjson_base_url):
    response = get_comments(dummyjson_base_url)
    assert response.status_code == 200
    response_body = response.json()
    validate_schema(response_body, REQUIRED_COMMENTS_CATALOG_FIELDS)
    assert len(response_body["comments"]) > 0
    assert len(response_body["comments"]) == response_body["total"]
    comment_ids = []
    for comment in response_body["comments"]:
        validate_comment_data(comment)
        comment_ids.append(comment["id"])

    assert len(comment_ids) == len(set(comment_ids))


@pytest.mark.parametrize("comment_id, expected_comment_id",
                         [
                             (1, 1), (150, 150), (340, 340)
                         ])
def test_get_comment_by_id(dummyjson_base_url, comment_id, expected_comment_id):
    response = get_comments_by_id(dummyjson_base_url, comment_id)
    assert response.status_code == 200
    comment = response.json()
    validate_comment_data(comment)
    assert comment["id"] == expected_comment_id


@pytest.mark.parametrize("limit, skip",
                         [
                             (5, 5), (10, 5), (5, 10), (200, 1), (1, 200)
                         ]
                         )
def test_get_comments_pagination(dummyjson_base_url, limit, skip):
    response = get_comments(dummyjson_base_url, limit=limit, skip=skip)
    assert response.status_code == 200
    response_body = response.json()
    assert response_body["limit"] == limit
    assert response_body["skip"] == skip
    comments = response_body["comments"]
    assert len(comments) == limit
    all_comments = get_all_comments(dummyjson_base_url)
    all_ids = [comment["id"] for comment in all_comments]

    expected_ids = all_ids[skip:skip + limit]
    actual_ids = [
        comment["id"] for comment in response.json()["comments"]
    ]
    assert actual_ids == expected_ids, (
        f"Expected IDs: {expected_ids}, Actual IDs: {actual_ids}"
    )


@pytest.mark.parametrize("post_id",
    [
        1, 20, 50, 80, 120
    ]
)
def test_get_comments_by_post_id(dummyjson_base_url, post_id):
    response = get_comments_by_post_id(dummyjson_base_url, post_id)
    assert response.status_code == 200
    response_body = response.json()
    validate_schema(response_body, REQUIRED_COMMENTS_CATALOG_FIELDS)
    comments = response_body["comments"]
    assert len(comments) > 0
    for comment in comments:
        validate_comment_data(comment)
        assert comment["postId"] == post_id
    all_comments = get_all_comments(dummyjson_base_url)
    expected_ids = {
        comment["id"]
        for comment in all_comments
        if comment["postId"] == post_id    }
    actual_comments = response.json()["comments"]
    actual_ids = {comment["id"] for comment in actual_comments}

    assert len(actual_comments) == len(actual_ids)

    assert actual_ids == expected_ids, (
        f"Missing IDs: {expected_ids - actual_ids}, "
        f"Unexpected IDs: {actual_ids - expected_ids}"    )

def test_comments_pagination_no_overlap(dummyjson_base_url):
    response_1 = get_comments(dummyjson_base_url,limit=10,skip=0)
    response_2 = get_comments(dummyjson_base_url,limit=10,skip=10)
    assert response_1.status_code == 200
    assert response_2.status_code == 200
    comments_1 = response_1.json()["comments"]
    comments_2 = response_2.json()["comments"]
    assert len(comments_1) == 10
    assert len(comments_2) == 10
    ids_1, ids_2 = [], []
    for comment in comments_1:
        ids_1.append(comment["id"])
    for comment in comments_2:
        ids_2.append(comment["id"])
    overlap = set(ids_1).intersection(set(ids_2))
    assert len(overlap) == 0

@pytest.mark.parametrize(
    "comment_id, expected_error_id",
    [
        pytest.param(0, "0", id="zero_id"),
        pytest.param(-1, "-1", id="negative_id"),
        pytest.param(1000, "1000", id="non_existing_id"),
        pytest.param(341, "341", id="out_of_range_id"),
        pytest.param("abc", "abc", id="non_numeric_id"),
    ]
)
def test_negative_flow(dummyjson_base_url, comment_id, expected_error_id):
    response = get_comments_by_id(dummyjson_base_url, comment_id)
    assert response.status_code == 404
    expected_response = {"message": f"Comment with id '{expected_error_id}' not found"}
    assert response.json() == expected_response
