from playwright.sync_api import Page, expect

import saucedemo_locators as loc


def login(page: Page, username: str, password: str):
    page.goto("https://www.saucedemo.com/")
    page.locator(loc.USERNAME_FIELD).fill(username)
    page.locator(loc.PASSWORD_FIELD).fill(password)
    page.locator(loc.LOGIN_BUTTON).click()


def complete_login(page: Page):
    login(page, "standard_user", "secret_sauce")


def navigate_to_checkout(page: Page):
    complete_login(page)
    products = page.locator(loc.PRODUCTS)
    backpack_name = "Sauce Labs Backpack"
    backpack = products.filter(has_text=backpack_name)
    button = backpack.locator(loc.INVENTORY_ACTION_BUTTON)
    button.click()
    expect(page.locator(loc.CART_BADGE)).to_have_text("1")
    expect(button).to_have_text("Remove")
    page.locator(loc.CART_LINK).click()
    expect(page).to_have_url("https://www.saucedemo.com/cart.html")
    cart_products = page.locator(loc.PRODUCTS)
    expect(cart_products).to_have_count(1)
    page.locator(loc.CHECKOUT_BUTTON).click()
    expect(page).to_have_url("https://www.saucedemo.com/checkout-step-one.html")

def open_practicesoftwaretesting(page: Page):
    page.goto("https://practicesoftwaretesting.com")
    expect(page).to_have_url("https://practicesoftwaretesting.com/")
