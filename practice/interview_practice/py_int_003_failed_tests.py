import pytest

MIXED_RESULTS = [
    {"name": "Login", "module": "Auth", "status": "FAIL"},
    {"name": "Logout", "module": "Auth", "status": "PASS"},
    {"name": "Add Product", "module": "Cart", "status": "FAIL"},
    {"name": "Remove Product", "module": "Cart", "status": "PASS"},
    {"name": "Reset Password", "module": "Auth", "status": "FAIL"},
    {"name": "Checkout", "module": "Payment", "status": "FAIL"},
    {"name": "Add Product", "module": "Cart", "status": "FAIL"},

]

ALL_PASSED = [
    {"name": "Login", "module": "Auth", "status": "PASS"},
    {"name": "Logout", "module": "Auth", "status": "PASS"},
    {"name": "Add Product", "module": "Cart", "status": "PASS"},
    {"name": "Remove Product", "module": "Cart", "status": "PASS"},
    {"name": "Reset Password", "module": "Auth", "status": "PASS"},
    {"name": "Checkout", "module": "Payment", "status": "PASS"}]

EMPTY_RESULTS = []

ALL_FAIL = [{"name": "Login", "module": "Auth", "status": "FAIL"},
    {"name": "Logout", "module": "Auth", "status": "FAIL"},
    {"name": "Add Product", "module": "Cart", "status": "FAIL"},
    {"name": "Remove Product", "module": "Cart", "status": "FAIL"},
    {"name": "Reset Password", "module": "Auth", "status": "FAIL"},
    {"name": "Checkout", "module": "Payment", "status": "FAIL"}]

def count_failed_tests(results):
    failed_tests = {}
    for result in results:
        if result["status"] == "FAIL":
            module = result["module"]
            if module in failed_tests:
                failed_tests[module] += 1
            else:
                failed_tests[module] = 1
    return failed_tests


@pytest.mark.parametrize("results, expected_result", [
    (MIXED_RESULTS, {"Auth": 2, "Cart": 2, "Payment": 1}),
    (ALL_PASSED, {}),
    (EMPTY_RESULTS, {}),
    (ALL_FAIL, {"Auth": 3, "Cart": 2, "Payment": 1})
])
def test_count_tests(results, expected_result):
    actual_result = count_failed_tests(results)
    assert actual_result == expected_result
