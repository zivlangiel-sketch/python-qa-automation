import pytest

def is_valid_response_time(time):
    if time <= 300:
        return True
    else:
        return False

@pytest.mark.parametrize("time, expected",
[(150, True), (300, True), (302, False), (450, False)])

def test_response_time(time, expected):
    actual = is_valid_response_time(time)
    assert actual == expected



