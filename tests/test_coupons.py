import pytest
from coupons import validate_coupon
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
