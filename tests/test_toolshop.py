import pytest
import toolshop_locators as loc
from playwright.sync_api import expect, Page
from ui_helpers import open_practicesoftwaretesting


def test_search_add_and_remove_product(page: Page):
    open_practicesoftwaretesting(page)
    search_field = page.locator(loc.HOME_PAGE_SEARCH_INPUT)
    search_button = page.locator(loc.HOME_PAGE_SEARCH_BUTTON)
    search_list = page.locator(loc.HOME_PAGE_SEARCH_RESULTS)
    search_item = search_list.locator(loc.HOME_PAGE_PRODUCT_CARD)

    expect(search_field).to_have_attribute("placeholder", "Search")
    search_field.fill("Hammer")
    expect(search_field).to_have_value("Hammer")
    search_button.click()
    expect(search_item).not_to_have_count(0)

    for item in search_item.all():
        item_name = item.locator(loc.HOME_PAGE_PRODUCT_NAME)
        item_price = item.locator(loc.HOME_PAGE_PRODUCT_PRICE)
        expect(item_name).to_be_visible()
        expect(item_name).to_contain_text("hammer", ignore_case=True)
        expect(item_price).to_be_visible()

    claw_hammer = search_item.filter(has_text="Claw Hammer with Shock Reduction Grip")
    expect(claw_hammer).to_have_count(1)
    claw_hammer_name = claw_hammer.locator(loc.HOME_PAGE_PRODUCT_NAME).inner_text()
    claw_hammer_price = claw_hammer.locator(loc.HOME_PAGE_PRODUCT_PRICE).inner_text().replace("$", "")
    product_href = claw_hammer.get_attribute("href")

    claw_hammer.click()
    expect(page).to_have_url(
        f"https://practicesoftwaretesting.com{product_href}")
    expect(page.locator(loc.HOME_PAGE_PRODUCT_NAME)).to_have_text(claw_hammer_name)
    expect(page.locator(loc.PRODUCT_PAGE_UNIT_PRICE)).to_have_text(claw_hammer_price)
    expect(page.locator(loc.PRODUCT_PAGE_QUANTITY_INPUT)).to_have_value("1")
    page.locator(loc.PRODUCT_PAGE_INCREASE_QUANTITY_BUTTON).click()
    expect(page.locator(loc.PRODUCT_PAGE_QUANTITY_INPUT)).to_have_value("2")
    page.locator(loc.PRODUCT_PAGE_ADD_TO_CART_BUTTON).click()
    expect(page.locator(loc.PRODUCT_PAGE_CONFIRMATION_TOAST)).to_have_text("Product added to shopping cart.")
    expect(page.locator(loc.PRODUCT_PAGE_NAV_CART)).to_be_visible()
    expect(page.locator(loc.PRODUCT_PAGE_NAV_CART_COUNTER)).to_have_text("2")
    page.locator(loc.PRODUCT_PAGE_NAV_CART).click()
    expect(page).to_have_url("https://practicesoftwaretesting.com/checkout")
    cart_body = page.locator("tbody")
    product_rows = cart_body.get_by_role("row")
    expect(product_rows).to_have_count(1)
    expect(product_rows.locator(loc.CART_PAGE_PRODUCT_TITLE)).to_have_text(claw_hammer_name)
    expect(product_rows.locator(loc.CART_PAGE_PRODUCT_QUANTITY)).to_have_value("2")
    expect(product_rows.locator(loc.CART_PAGE_PRODUCT_PRICE)).to_have_text(claw_hammer_price)
