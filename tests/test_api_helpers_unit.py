import pytest

from api_helpers import validate_schema


def test_schema_accepts_valid_data():
    data = {
        "id": 1,
        "name": "David",
        "active": True
    }
    required_fields = {
        "id": int,
        "name": str,
        "active": bool
    }

    validate_schema(data, required_fields)


@pytest.mark.parametrize("value", [True, False])
def test_schema_rejects_boolean_as_integer(value):
    data = {"id": value}
    required_fields = {"id": int}

    with pytest.raises(AssertionError):
        validate_schema(data, required_fields)


def test_schema_rejects_missing_field():
    data = {
        "name": "David",
        "active": True
    }
    required_fields = {
        "id": int,
        "name": str,
        "active": bool
    }

    with pytest.raises(AssertionError):
        validate_schema(data, required_fields)


@pytest.mark.parametrize("data", [
    {"id": "23", "name": "David", "active": True},
    {"id": 2, "name": 2, "active": True},
    {"id": 2, "name": "David", "active": 1}
])
def test_schema_rejects_wrong_fields_type(data):
    required_fields = {
        "id": int,
        "name": str,
        "active": bool
    }

    with pytest.raises(AssertionError):
        validate_schema(data, required_fields)


def test_schema_rejects_empty_data():
    data = {}
    required_fields = {
        "id": int,
        "name": str,
        "active": bool
    }

    with pytest.raises(AssertionError):
        validate_schema(data, required_fields)


def test_schema_accepts_extra_fields():
    data = {
        "id": 1,
        "name": "David",
        "active": True,
        "family_id": 100
    }
    required_fields = {
        "id": int,
        "name": str,
        "active": bool
    }

    validate_schema(data, required_fields)


@pytest.mark.parametrize("value", [10, 10.5, 0, -5])
def test_schema_accepts_multiple_allowed_types(value):
    data = {"price": value}
    required_fields = {"price": (int, float)}

    validate_schema(data, required_fields)


@pytest.mark.parametrize("value", [
    True,
    False,
    "10",
    None,
    [],
    {}
])
def test_schema_rejects_invalid_numeric_types(value):
    data = {"price": value}
    required_fields = {"price": (int, float)}

    with pytest.raises(AssertionError):
        validate_schema(data, required_fields)