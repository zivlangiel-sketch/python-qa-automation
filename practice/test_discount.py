import pytest

def is_eligible_for_discount(amount, is_member, is_blocked):
    if is_blocked == False and (amount >=200 and is_member == True or amount >= 500):
        return True
    else:
        return False

@pytest.mark.parametrize("amount, is_member, is_blocked, expected",[
    (100, True, False, False),
    (200, True, False, True),
    (350, True, False, True),
    (199, True, False, False),
    (499, False, False, False),
    (500, False, False, True),
    (600, False, False, True),
    (200, True, True, False),
    (600, True, True, False),
    (600, False, True, False),
])
def test_discount_eligibility(amount, is_member, is_blocked, expected):
    result = is_eligible_for_discount(amount, is_member, is_blocked)
    assert result == expected
