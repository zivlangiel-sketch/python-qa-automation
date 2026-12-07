from playwright.sync_api import Page

class HomePage:

    def __init__(self, page: Page):
        self.page = page
        self.books_link = page.locator(".block-category-navigation").get_by_role("link", name="Books", exact=True)


    def open(self):
        self.page.goto("https://demowebshop.tricentis.com/")

    def go_to_books(self):
        self.books_link.click()


