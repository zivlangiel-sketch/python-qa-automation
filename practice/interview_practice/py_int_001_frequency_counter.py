def count_occurrences(items):
    counts = {}
    for item in items:
        if item in counts:
            counts[item] += 1
        else:
            counts[item] = 1

    return counts

result = count_occurrences(["PASS", "FAIL", "PASS", "SKIP", "FAIL", "PASS"])
print(result)