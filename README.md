# Python QA Automation

A hands-on QA automation portfolio focused on REST API testing and browser-based UI automation using Python.

## Tech Stack

- Python 3.12
- Pytest
- Requests
- Playwright
- Git & GitHub

## What's Covered

### API Testing — DummyJSON & JSONPlaceholder

- Authentication and authorization
- Positive and negative test scenarios
- JSON schema and data validation
- Pagination, filtering and search
- Cross-endpoint data consistency
- Business logic validation
- Parametrized test cases
- Authenticated end-to-end flows

### UI Testing — SauceDemo

- Positive and negative login scenarios
- Product inventory validation
- Shopping cart operations
- End-to-end checkout
- Required field validation
- Scoped locators and reusable UI helpers

## Project Structure

```
tests/                  Automated test suite
practice/               Learning exercises
reference/              Technical reference
api_helpers.py          Reusable API functions
ui_helpers.py           Reusable UI functions
saucedemo_locators.py   Centralized selectors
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

Run UI tests only:

```bash
python -m pytest tests/test_saucedemo.py -v
```

## Latest Run

December 1, 2026:
```
133 passed, 1 warning in 79.14s
```

All collected test cases passed. One deprecation warning remains in the Playwright pytest integration.

## Test Design Approach

- Risk-based coverage of positive and negative scenarios
- Reusable helpers to reduce code duplication
- Centralized UI selectors
- Independent test execution
- Explicit assertions for expected application behavior

## Next Steps

- Strengthen pagination and filtering validation
- GitHub Actions integration
- Page Object Model implementation
- Expand UI and API coverage