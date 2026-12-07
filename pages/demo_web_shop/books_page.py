from playwright.sync_api import Page

class BooksPage:

    def __init__(self, page : Page):
        self.page = page
        self.products_grid = page.locator(".product-grid")
        self.products = self.products_grid.locator(".product-item")
        self.cart_quantity = self.page.locator(".cart-qty")

    def get_book(self, book_name):
        book_title = self.page.get_by_role("heading", name=book_name, exact=True)
        return self.products.filter(has=book_title)

    def get_book_price(self, book_name):
        book = self.get_book(book_name)
        actual_price = book.locator(".actual-price")
        return actual_price.inner_text()

    def add_book_to_cart(self, book_name):
        book = self.get_book(book_name)
        add_to_cart_button = book.get_by_role("button",name="Add to cart", exact=True)
        add_to_cart_button.click()
