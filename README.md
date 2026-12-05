# Python QA Automation

[![Tests](https://github.com/zivlangiel-sketch/python-qa-automation/actions/workflows/tests.yml/badge.svg?branch=master)](https://github.com/zivlangiel-sketch/python-qa-automation/actions/workflows/tests.yml)

A hands-on QA automation portfolio focused on REST API testing, browser-based UI automation, and continuous integration using Python.

## Tech Stack

- Python 3.12
- Pytest
- Requests
- Playwright (Chromium)
- Git & GitHub
- GitHub Actions (CI)
- JUnit XML & GitHub Actions Job Summaries

## What's Covered

### API Testing - DummyJSON & JSONPlaceholder

- Authentication and authorization
- Positive and negative test scenarios
- JSON schema and data validation
- Pagination, filtering and search
- Cross-endpoint data consistency
- Business logic validation
- Parametrized test cases
- Authenticated end-to-end flows

### Unit Testing

- Schema validation
- Data type validation
- Edge cases and invalid inputs
- API helper validation

### UI Testing - SauceDemo

- Positive and negative login scenarios
- Product inventory validation
- Shopping cart operations
- End-to-end checkout
- Required field validation
- Scoped locators and reusable UI helpers

### UI Testing - Toolshop

- Product search and search relevance
- API-to-UI search result validation
- Product details validation
- Shopping cart operations
- Quantity and price calculations
- Product removal and empty cart validation

## Continuous Integration

GitHub Actions runs two independent jobs in parallel on Ubuntu runners:

| Job | Scope |
|---|---|
| api-tests | REST API and unit tests |
| ui-tests | Playwright UI tests against SauceDemo |

The workflow is triggered by pushes, pull requests, and manual execution.

Both jobs use a centrally defined Python version and install project dependencies from requirements.txt.

Each job generates a JUnit XML report and publishes a test execution summary directly in GitHub Actions, including:

- Total test cases
- Passed
- Failed
- Errors
- Skipped

Test summaries are generated even when tests fail, provided a valid report is available.

## Latest Verified Test Results

Verified on December 5, 2026.

| Test suite | Passed | Failed |
|---|---:|---:|
| API & Unit (CI) | 132 | 0 |
| SauceDemo UI (CI) | 17 | 0 |
| Total CI | 149 | 0 |
| Full local regression | 150 | 0 |

CI results refer to workflow run #8, commit 0cb15d2.

The full local regression includes Toolshop, which is currently excluded from CI.

See the [GitHub Actions tab](https://github.com/zivlangiel-sketch/python-qa-automation/actions/workflows/tests.yml) for current execution status, logs, and test summaries.

## Project Structure

```
.github/workflows/      CI workflow configuration
scripts/                Test reporting utilities
tests/                  Automated test suite
practice/               Learning exercises
reference/              Technical reference
api_helpers.py          Reusable API functions
ui_helpers.py           Reusable UI functions
saucedemo_locators.py   Centralized SauceDemo selectors
toolshop_locators.py    Centralized Toolshop selectors
pytest.ini              Pytest configuration
requirements.txt        Project dependencies
```

## How to Run

Install dependencies:

```bash
python -m pip install -r requirements.txt
python -m playwright install chromium
```

Run the full test suite:

```bash
python -m pytest -v
```

Run API and unit tests only:

```bash
python -m pytest tests/ --ignore=tests/test_saucedemo.py --ignore=tests/test_toolshop.py -v
```

Run SauceDemo UI tests:

```bash
python -m pytest tests/test_saucedemo.py -v
```

Run Toolshop UI tests:

```bash
python -m pytest tests/test_toolshop.py -v
```

## Known Limitations

Toolshop tests are currently excluded from CI due to previously reported access restrictions affecting GitHub-hosted runners.

Toolshop tests remain part of the local regression suite.

The API and UI tests use external demo applications, so execution may be affected by external service availability.

## Test Design Approach

- Risk-based coverage of positive and negative scenarios
- Reusable helpers to reduce code duplication
- Centralized UI selectors
- Independent test execution
- Explicit assertions for expected application behavior
- API-to-UI data consistency validation
- Separation of API and browser-based CI jobs

## Next Steps

- Improve locator reliability and maintainability
- Implement Page Object Model (POM)
- Extend full-catalog pagination and search validation
- Improve test stability and CI compatibility
- Expand UI and API coverage