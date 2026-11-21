import pytest


def calculate_final_price(price, discount_percent):
    """Return final price after discount, or None for invalid inputs."""
    if type(price) is not int or price <= 0:
        return None
    if type(discount_percent) is not int or discount_percent < 0 or discount_percent >= 100:
        return None

    return price - discount_percent


@pytest.mark.parametrize(
    "price, discount_percent, expected",
    [
        (200, 10, 180),
        (100, 0, 100),
        (100, 100, 0),
        (50, 50, 25),
        (0, 10, None),
        (100, -1, None),
    ],
    ids=[
        "ten_percent",
        "zero_percent",
        "full_discount",
        "half_discount",
        "invalid_price",
        "negative_discount",
    ],
)
def test_calculate_final_price(price, discount_percent, expected):
    actual = calculate_final_price(price, discount_percent)
    assert actual == expected
