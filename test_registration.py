import pytest

def can_register(age):
    if age >= 18:
        return True
    else:
        return False

@pytest.mark.parametrize("age, expected",[
    (15, False), (17, False), (18, True), (25, True), (65, True)
])

def test_registration(age, expected):
    actual = can_register(age)
    assert actual == expected