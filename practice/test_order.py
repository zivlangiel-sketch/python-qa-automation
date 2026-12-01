import pytest

amount = 0
is_logged_in = True



def can_place_order(amount, is_logged_in):
    if amount >= 100 and is_logged_in:
        return True
    else:
        return False

@pytest.mark.parametrize("amount, is_logged_in, expected", [
    (50, True, False),
    (100, True, True),
    (250, True, True),
    (150, False, False),
    (100, False, False),
    (99, True, False)

])
def test_place_order(amount, is_logged_in, expected):
    actual = can_place_order(amount, is_logged_in)
    assert actual == expected
