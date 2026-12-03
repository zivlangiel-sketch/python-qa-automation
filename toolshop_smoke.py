import pytest
from playwright.sync_api import Page, expect


@pytest.mark.parametrize("attempt", range(6))
def test_toolshop_stability(page: Page, attempt):
    response = page.goto(
        "https://practicesoftwaretesting.com/"
    )
    assert response.status == 200

    expect(
        page.locator('[data-test="product-name"]')
    ).not_to_have_count(0)