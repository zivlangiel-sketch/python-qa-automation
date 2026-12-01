import pytest
from playwright.sync_api import Page, expect
import saucedemo_locators as loc
from ui_helpers import login, complete_login, navigate_to_checkout


def test_homepage_title(page: Page):
    page.goto("https://www.saucedemo.com/")
    expect(page).to_have_title("Swag Labs")

def test_valid_login(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.locator(loc.USERNAME_FIELD).fill("standard_user")
    page.locator(loc.PASSWORD_FIELD).fill("secret_sauce")
    page.locator(loc.LOGIN_BUTTON).click()
    expect(page.locator(loc.PRODUCTS_HEADLINE)).to_be_visible()
    expect(page.locator(loc.PRODUCTS_HEADLINE)).to_have_text("Products")
    expect(page.locator(loc.PRODUCTS).first).to_be_visible()
    expect(page.locator(loc.PRODUCTS)).to_have_count(6)

@pytest.mark.parametrize("username, password, expected_error_message",
                         [
                             ("standard_user", "wrong_password",
                              "Epic sadface: Username and password do not match any user in this service"),
                             ("wrong_user", "secret_sauce",
                              "Epic sadface: Username and password do not match any user in this service"),
                             ("locked_out_user", "secret_sauce", "Epic sadface: Sorry, this user has been locked out."),
                             ("", "secret_sauce", "Epic sadface: Username is required"),
                             ("standard_user", "", "Epic sadface: Password is required"),
                             ("", "", "Epic sadface: Username is required")])
def test_invalid_login(page: Page, username, password, expected_error_message):
    page.goto("https://www.saucedemo.com/")
    username_field = page.locator('[data-test="username"]')
    password_field = page.locator('[data-test="password"]')
    login_button = page.locator("[data-test=\"login-button\"]")
    error_message = page.locator("[data-test=\"error\"]")

    username_field.fill(username)
    password_field.fill(password)
    login_button.click()
    expect(error_message).to_be_visible()
    expect(error_message).to_have_text(expected_error_message)
    expect(page).to_have_url("https://www.saucedemo.com/")

def test_product_inventory(page: Page):
    login(page, "standard_user", "secret_sauce")
    inventory = page.locator(loc.INVENTORY_LIST)
    products = inventory.locator(loc.PRODUCTS)
    expect(products).to_have_count(6)
    bike_light = products.filter(has_text="Sauce Labs Bike Light")
    expect(bike_light).to_have_count(1)
    expect(bike_light.locator(loc.PRODUCT_NAME)).to_have_text("Sauce Labs Bike Light")
    expect(bike_light.locator(loc.INVENTORY_ITEM_PRICE)).to_have_text("$9.99")

def test_add_product_to_cart(page: Page):
    login(page, "standard_user", "secret_sauce")
    backpack = page.locator(loc.PRODUCTS).filter(has_text="Sauce Labs Backpack")
    button = backpack.locator(loc.INVENTORY_ACTION_BUTTON)
    expect(button).to_have_text("Add to cart")
    button.click()
    expect(button).to_have_text("Remove")

    cart_badge = page.locator(loc.CART_BADGE)
    expect(cart_badge).to_have_text("1")
    cart_button = page.locator(loc.CART_LINK)
    cart_button.click()

    cart = page.locator(loc.CART_LIST)
    expect(cart.locator(loc.PRODUCTS)).to_have_count(1)
    expect(cart.locator(loc.PRODUCT_NAME)).to_have_text("Sauce Labs Backpack")

def test_all_inventory_products(page: Page):
    login(page,"standard_user","secret_sauce")
    inventory_list  = page.locator(loc.INVENTORY_LIST)
    products_list = inventory_list.locator(loc.PRODUCTS)
    expect(products_list).to_have_count(6)
    products = products_list.all()
    for product in products:
        product_name = product.locator(loc.PRODUCT_NAME)
        product_price = product.locator(loc.INVENTORY_ITEM_PRICE)
        add_button = product.locator(loc.INVENTORY_ACTION_BUTTON)

        expect(product_name).to_be_visible()
        expect(product_price).to_be_visible()
        expect(add_button).to_be_visible()
        expect(add_button).to_have_text("Add to cart")

def test_multiple_products_cart(page: Page):
    complete_login(page)
    inventory_list = page.locator(loc.INVENTORY_LIST)
    products_list = inventory_list.locator(loc.PRODUCTS)
    expect(products_list).to_have_count(6)
    for product in products_list.all():
        product.locator(loc.INVENTORY_ACTION_BUTTON).click()
    cart_badge = page.locator(loc.CART_BADGE)
    expect(cart_badge).to_have_text("6")
    cart_button = page.locator(loc.CART_LINK)
    cart_button.click()

    cart_list = page.locator(loc.CART_LIST)
    cart_products = cart_list.locator(loc.PRODUCTS)
    expect(cart_products).to_have_count(6)
    backpack = cart_products.filter(has_text="Sauce Labs Backpack")
    button = backpack.get_by_role("button", name= "Remove")
    button.click()
    expect(backpack).not_to_be_visible()
    expect(cart_products).to_have_count(5)
    expect(cart_badge).to_have_text("5")

def test_add_bike_light_to_cart(page: Page):
    complete_login(page)
    inventory_list = page.locator(loc.INVENTORY_LIST)
    products = inventory_list.locator(loc.PRODUCTS)
    expect(products).to_have_count(6)
    bike_light = products.filter(has_text="Sauce Labs Bike Light")
    price = bike_light.locator(loc.INVENTORY_ITEM_PRICE)
    expect(price).to_have_text("$9.99")
    button = bike_light.locator(loc.INVENTORY_ACTION_BUTTON)
    button.click()
    cart_badge = page.locator(loc.CART_BADGE)
    expect(cart_badge).to_have_text("1")
    expect(button).to_have_text("Remove")
    cart_button = page.locator('[data-test="shopping-cart-link"]')
    cart_button.click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    cart_list = page.locator(loc.CART_LIST)
    cart_items = cart_list.locator(loc.PRODUCTS)
    expect(cart_items).to_have_count(1)
    expect(cart_items.locator(loc.PRODUCT_NAME)).to_have_text("Sauce Labs Bike Light")

def test_complete_checkout(page: Page):
    complete_login(page)
    product = page.locator(loc.PRODUCTS)
    backpack_name = "Sauce Labs Backpack"
    backpack_price = "$29.99"
    backpack = product.filter(has_text=backpack_name)
    expect(backpack.locator(loc.INVENTORY_ITEM_PRICE)).to_have_text(backpack_price)
    button = backpack.locator(loc.INVENTORY_ACTION_BUTTON)
    button.click()
    expect(button).to_have_text("Remove")
    expect(page.locator(loc.CART_BADGE)).to_have_text("1")
    expect(button).to_have_text("Remove")
    page.locator(loc.CART_LINK).click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    cart_products = page.locator(loc.PRODUCTS)
    expect(cart_products).to_have_count(1)
    expect(cart_products.locator(loc.PRODUCT_NAME)).to_have_text(backpack_name)
    page.locator(loc.CHECKOUT_BUTTON).click()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")
    first_name_field = page.locator(loc.CHECKOUT_FIRST_NAME_FIELD)
    expect(first_name_field).to_have_attribute("placeholder","First Name")
    first_name_field.fill("inigo")
    expect(first_name_field).to_have_value("inigo")
    last_name_field = page.locator('[data-test="lastName"]')
    expect(last_name_field).to_have_attribute("placeholder", "Last Name")
    last_name_field.fill("montoya")
    expect(last_name_field).to_have_value("montoya")
    zip_field = page.locator("#postal-code")
    expect(zip_field).to_have_attribute("placeholder","Zip/Postal Code")
    zip_field.fill("55555")
    expect(zip_field).to_have_value("55555")
    page.locator("#continue").click()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-two.html")
    cart_products = page.locator(loc.PRODUCTS)
    expect(cart_products.locator('[data-test="inventory-item-name"]')).to_have_text(backpack_name)
    expect(cart_products.locator('[data-test="inventory-item-price"]')).to_have_text(backpack_price)
    page.locator("#finish").click()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-complete.html")
    expect(page.locator('[data-test="pony-express"]')).to_be_visible()
    expect(page.locator('[data-test="complete-header"]')).to_be_visible()
    expect(page.locator('[data-test="complete-header"]')).to_have_text("Thank you for your order!")
    expect(page.locator(".complete-text")).to_be_visible()
    expect(page.locator(".complete-text")).to_have_text("Your order has been dispatched, and will arrive just as fast as the pony can get there!")

@pytest.mark.parametrize("first_name, last_name, zip_code, expected_error",
    [
        ("","Cohen","55555","Error: First Name is required"),
("David","","55555","Error: Last Name is required"),
("David","Cohen","","Error: Postal Code is required"),
    ]
)
def test_checkout_required_fields(page: Page,first_name, last_name, zip_code, expected_error):
    navigate_to_checkout(page)
    page.locator(loc.CHECKOUT_FIRST_NAME_FIELD).fill(first_name)
    page.locator(loc.LAST_NAME_FIELD).fill(last_name)
    page.locator(loc.ZIP_CODE).fill(zip_code)
    page.locator(loc.CHECKOUT_CONTINUE_BUTTON).click()
    error_message = page.locator(loc.CHECKOUT_ERROR_MESSAGE)
    expect(error_message).to_be_visible()
    expect(error_message).to_have_text(expected_error)
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")



















    # page.pause()
