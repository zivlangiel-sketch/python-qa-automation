import os
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def main():
    report_path = Path(sys.argv[1])
    suite_name = sys.argv[2]

    try:
        root = ET.parse(report_path).getroot()
    except (OSError, ET.ParseError):
        summary = (
            f"## {suite_name}\n\n"
            "Test report is missing or invalid.\n"
        )
        exit_code = 1
    else:
        cases = list(root.iter("testcase"))
        total = len(cases)
        passed = failed = errors = skipped = 0

        for case in cases:
            if case.find("error") is not None:
                errors += 1
            elif case.find("failure") is not None:
                failed += 1
            elif case.find("skipped") is not None:
                skipped += 1
            else:
                passed += 1

        summary = (
            f"## {suite_name}\n\n"
            "| Result | Count |\n"
            "|---|---:|\n"
            f"| Total | {total} |\n"
            f"| Passed | {passed} |\n"
            f"| Failed | {failed} |\n"
            f"| Errors | {errors} |\n"
            f"| Skipped | {skipped} |\n\n"
        )
        exit_code = 0

    summary_path = os.getenv("GITHUB_STEP_SUMMARY")

    if summary_path:
        with open(summary_path, "a", encoding="utf-8") as file:
            file.write(summary)
    else:
        print(summary)

    return exit_code


if __name__ == "__main__":
    sys.exit(main())