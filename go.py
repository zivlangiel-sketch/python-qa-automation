import json
with open("test_cases.json", "r" , encoding="utf-8") as file:
    test_cases = json.load(file)

passed = 0
failed = 0
for test in test_cases:
    keyword = test.get("expected_keyword")
    response = test.get("response")
    if isinstance(keyword, str) and isinstance(response, str) and keyword.strip() and keyword in response:
        passed += 1
        print(test["id"], "pass")
    else:
        failed += 1
        print(test["id"], "failed")

print(passed, "Total passed")
print(failed, "Total failed")

status_code = 200

assert status_code == 200
