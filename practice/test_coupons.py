import pytest
from coupons import validate_coupon

@pytest.fixture
def valid_coupon():
    return { "code": "SAVE20",
             "discount": 20,
             "active": True
            }


##############################
@pytest.mark.parametrize("coupon, expected", [({"code": "super1", "active": False, "discount": 45}, True),
                                              ({"code": "super2", "active": True, "discount": 31}, False),
                                              ({"code": "super3", "active": True, "discount": 30}, True),
                                              ({"code": "   ", "active": True, "discount": 30}, False),
                                              ({"active": True, "discount": 30}, False),
                                              ({"code": "super6", "active": True, "discount": 0}, False),
                                              ({"code": "super7", "active": False, "discount": 50}, True),
                                              ({"code": "super8", "active": 1, "discount": 10}, False),
                                              ])
def test_validate_coupon(coupon, expected):
    assert validate_coupon(coupon) == expected

###############################################################
@pytest.mark.parametrize(
    "discount, active, expected",
    [
    (20, True, True),
    (35, True, False),
    (45, False, True),
    ])


def test_valid_coupon_with_fixture(valid_coupon, discount, active, expected):
    coupon = valid_coupon.copy()
    coupon["discount"] = discount
    coupon["active"] = active

    actual = validate_coupon(coupon)
    assert actual == expected
