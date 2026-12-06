import saucedemo_locators as loc


class LoginPage:

    def __init__(self, page):
        self.page = page
        self.error_message = page.locator(loc.LOGIN_ERROR_MESSAGE)
        self.username_field = page.locator(loc.USERNAME_FIELD)
        self.password_field = page.locator(loc.PASSWORD_FIELD)
        self.login_button = page.locator(loc.LOGIN_BUTTON)

    def open(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, username, password):
        self.username_field.fill(username)
        self.password_field.fill(password)
        self.login_button.click()
