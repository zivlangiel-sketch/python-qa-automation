import pytest

def validate_order(order):
    req_fields = ["order_id", "total","paid"]
    for field in req_fields:
        if field not in order:
            return False

    order_id = order["order_id"]
    if type(order_id) is not int or order_id <= 0:
        return False
    total = order["total"]
    if type(total) is not int or total <0:
        return False
    paid = order["paid"]
    if type(paid) is not bool:
        return False
    if paid == True and total == 0:
        return False

    return True
###############################
@pytest.mark.parametrize("order, expected",[
    ({"order_id": 101, "total": 250, "paid": True}, True),
    ({"order_id": 102, "total": 0, "paid": False}, True),
    ({"order_id": 0, "total": 150, "paid": True}, False),
    ({"order_id": 104, "total": -20, "paid": True}, False),
    ({"order_id": 105, "total": 300, "paid": "yes"}, False),
    ({"order_id": 106, "total": 100}, False),
    ({"order_id": 107, "total": 0,"paid": True}, False)
], ids=["O1", "O2", "O3", "O4", "O5", "O6", "O7"])

def test_validate_order(order, expected):
    actual = validate_order(order)
    assert actual == expected


