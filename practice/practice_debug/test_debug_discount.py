import pytest


def calculate_final_price(price, discount_percent):
    if type(price) is not int or price <= 0:
        return None
    if type(discount_percent) is not int or not 0 <= discount_percent <= 100:
        return None
    return price - price * discount_percent / 100


@pytest.mark.parametrize(
    "price, discount_percent, expected",
    [
        (200, 10, 180),
        (100, 0, 100),
        (100, 100, 0),
        (50, 50, 25),
        (0, 10, None),
        (100, -1, None),
        (100, 101, None)
    ],

)
def test_calculate_final_price(price, discount_percent, expected):
    actual = calculate_final_price(price, discount_percent)
    assert actual == expected
