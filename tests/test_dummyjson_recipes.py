import pytest
import requests
from api_helpers import validate_schema, get_recipes, get_recipes_by_id, get_recipes_by_search, error_message
from pprint import pprint

REQUIRED_CATALOG_FIELDS = {
    "recipes": list,
    "total": int,
    "skip": int,
    "limit": int}
REQUIRED_RECIPE_FIELDS = {
    "id": int,
    "name": str,
    "ingredients": list,
    "instructions": list,
    "prepTimeMinutes": int,
    "cookTimeMinutes": int,
    "servings": int,
    "difficulty": str,
    "cuisine": str,
    "caloriesPerServing": int,
    "tags": list,
    "userId": int,
    "image": str,
    "rating": (int, float),
    "reviewCount": int,
    "mealType": list}

ALLOWED_DIFFICULTIES = ["Easy", "Medium", "Hard"]

def validate_recipe_data(recipe):
    validate_schema(recipe, REQUIRED_RECIPE_FIELDS)
    error_prefix = f"Recipe ID {recipe['id']}"
    assert recipe["id"] > 0  ,error_message(error_prefix,"id", ">0",recipe["id"])
    assert recipe["userId"] > 0, error_message(error_prefix,"userId", ">0",recipe["userId"])
    assert recipe["name"].strip() != "", error_message(error_prefix,"name", "not empty",recipe["name"])
    assert recipe["difficulty"] in ALLOWED_DIFFICULTIES, error_message(error_prefix,"difficulty", ALLOWED_DIFFICULTIES,recipe["difficulty"])
    assert recipe["cuisine"].strip() != "", error_message(error_prefix,"cuisine", "not empty",recipe["cuisine"])
    assert recipe["image"].strip() != "", error_message(error_prefix,"image", "not empty",recipe["image"])
    assert recipe["prepTimeMinutes"] >= 0  ,error_message(error_prefix,"prepTimeMinutes", ">= 0",recipe["prepTimeMinutes"])
    assert recipe["cookTimeMinutes"] >= 0  ,error_message(error_prefix,"cookTimeMinutes", ">= 0",recipe["cookTimeMinutes"])
    assert recipe["servings"] > 0  ,error_message(error_prefix,"servings", ">0",recipe["servings"])
    assert recipe["caloriesPerServing"] >= 0  ,error_message(error_prefix,"caloriesPerServing", ">=0",recipe["caloriesPerServing"])
    assert 0 <= recipe["rating"] <= 5, error_message(error_prefix,"rating", "Between 0 and 5 inclusive",recipe["rating"])
    assert recipe["reviewCount"] >= 0  ,error_message(error_prefix,"reviewCount", ">=0",recipe["reviewCount"])
    list_fields = ["ingredients", "instructions", "tags", "mealType"]
    for field in list_fields:
        if field != "tags":
            assert len(recipe[field]) > 0, error_message(error_prefix, field, "Non-empty list", recipe[field])
        for item in recipe[field]:
            assert isinstance(item, str) and item.strip() != "", (
                error_message(error_prefix, field, "Non-empty string", item)
            )


def test_get_recipes_schema_and_data(dummyjson_base_url):
    response = get_recipes(dummyjson_base_url,limit=0)
    assert response.status_code == 200
    catalogs_response_body = response.json()
    validate_schema(catalogs_response_body, REQUIRED_CATALOG_FIELDS)
    assert len(catalogs_response_body["recipes"]) == catalogs_response_body["total"],f"mismatch between the list's length and total field's value: {catalogs_response_body["total"]}"

    recipes = catalogs_response_body["recipes"]
    assert len(recipes) > 0, "No recipes returned"
    recipe_ids = []
    for recipe in recipes:
        validate_recipe_data(recipe)
        recipe_ids.append(recipe["id"])
    assert len(recipe_ids) == len(set(recipe_ids)), "duplicate id's found"

def test_get_recipes_by_id_schema(recipe_data):
    recipe = recipe_data(1)
    validate_recipe_data(recipe)

def test_get_recipes_by_search_schema(dummyjson_base_url):
    response = get_recipes_by_search(dummyjson_base_url,query="Margherita")
    assert response.status_code == 200
    response_body = response.json()
    validate_schema(response_body, REQUIRED_CATALOG_FIELDS)
    recipes = response_body["recipes"]
    assert len(recipes) > 0, "No recipes returned"
    recipe_ids = []
    for recipe in recipes:
        validate_recipe_data(recipe)
        recipe_ids.append(recipe["id"])
    assert len(recipe_ids) == len(set(recipe_ids)), "duplicate id's found"

@pytest.mark.parametrize("search_word",
    [
        "pizza","PIZZA","PiZzA","Italian"
    ]
)
def test_recipe_search_relevance(dummyjson_base_url,search_word):
    response = get_recipes_by_search(dummyjson_base_url,query=search_word)
    assert response.status_code == 200
    results = response.json()["recipes"]
    assert len(results) > 0
    for result in results:
        name_match = search_word.lower() in result["name"].lower()
        tag_match = False
        for tag in result["tags"]:
            if search_word.lower() in tag.lower():
                tag_match = True
        assert name_match or tag_match,  f"Recipe ID {result['id']} does not match search query '{search_word}'"

def test_recipe_search_case_insensitivity(dummyjson_base_url):
    response1 = get_recipes_by_search(dummyjson_base_url,query="pizza")
    assert response1.status_code == 200
    response2 = get_recipes_by_search(dummyjson_base_url,query="PIZZA")
    assert response2.status_code == 200






