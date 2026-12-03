from decimal import Decimal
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
    with page.expect_response(
            lambda response: (
                    response.url == "https://api.practicesoftwaretesting.com/products/search"
                    and response.request.method == "QUERY"
                    and response.request.post_data_json == {"q": "Hammer"}
            )
    ) as response_info:
        search_button.click()

    response = response_info.value
    assert response.status == 200
    products = response.json()["data"]
    expected_count = len(products)
    assert expected_count > 0
    expect(search_item).to_have_count(expected_count)
    expected_names = []
    for item in products:
        expected_names.append(item["name"])
    actual_names = search_item.locator(loc.HOME_PAGE_PRODUCT_NAME)
    expect(actual_names).to_have_text(expected_names)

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
    cart_body = page.locator(loc.CART_PAGE_ROWS)
    product_rows = cart_body.get_by_role("row")
    expect(product_rows).to_have_count(1)
    expect(product_rows.locator(loc.CART_PAGE_PRODUCT_TITLE)).to_have_text(claw_hammer_name)
    expect(product_rows.locator(loc.CART_PAGE_PRODUCT_QUANTITY)).to_have_value("2")
    expect(product_rows.locator(loc.CART_PAGE_PRODUCT_PRICE)).to_have_text(f"${claw_hammer_price}")
    unit_price = Decimal(
        product_rows.locator(loc.CART_PAGE_PRODUCT_PRICE)
        .inner_text()
        .replace("$", ""))
    expected_total = unit_price * 2
    expect(product_rows.locator(loc.CART_PAGE_PRODUCT_TOTAL_PRICE)
           ).to_have_text(f"${expected_total:.2f}")
    product_rows.locator(loc.CART_PAGE_PRODUCT_REMOVE_BTN).click()
    expect(product_rows).to_have_count(0)
    cart = page.locator("app-cart")
    empty_message = cart.get_by_text("The cart is empty. Nothing to display.", exact=True)
    expect(empty_message).to_be_visible()
