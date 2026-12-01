def count_status_codes(results):
    counts = {}
    for item in results:
        status_code = item["status_code"]
        if status_code in counts:
            counts[status_code] += 1
        else:
            counts[status_code] = 1
    return counts


results = [{"name": "Login", "status_code": 200},
           {"name": "Get Users", "status_code": 200},
           {"name": "Get Product", "status_code": 404},
           {"name": "Create User", "status_code": 201},
           {"name": "Get Order", "status_code": 404},
           {"name": "Get Comments", "status_code": 200}]

result = count_status_codes(results)
print(result)

results = [
    {"name": "Login", "status_code": 200},
    {"name": "Get Users", "status_code": 200}]

result = count_status_codes(results)
print(result)

results = []

result = count_status_codes(results)
print(result)
