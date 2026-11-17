import pytest
from pprint import pprint
import json
from pathlib import Path

file_path = Path(__file__).with_name("eval_cases.json")

with open(file_path, "r", encoding="utf-8") as file:
    data = json.load(file)
    pprint(data)

def test_json():
    assert isinstance(data, dict)
    assert "cases" in data
    assert isinstance(data["cases"], list)
    assert len(data["cases"]) > 0
    cases = data["cases"]
    for case in cases:
        assert isinstance(case, dict)
        assert "case_id" in case
        assert "expected" in case


def evaluate_case(case):
    if "actual" not in case:
        return False, "missing_actual"
    elif not isinstance(case["expected"], str) or not isinstance(case["actual"], str):
        return False, "invalid_type"
    elif case["actual"].strip() == "":
        return False, "empty_actual"
    elif case["actual"].strip() == case["expected"].strip():
        return True, "match"
    else:
        return False, "mismatch"


def test_evaluate_cases():
    cases = data["cases"]
    expected_results = {
        "C01": (True, "match"),
        "C02": (True, "match"),
        "C03": (False, "mismatch"),
        "C04": (False, "empty_actual"),
        "C05": (False, "invalid_type"),
        "C06": (False, "missing_actual")
    }
    for case in cases:
        passed, reason = evaluate_case(case)










