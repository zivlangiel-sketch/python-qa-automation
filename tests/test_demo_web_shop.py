from playwright.sync_api import expect
from pages.demo_web_shop.home_page import HomePage
from pages.demo_web_shop.books_page import BooksPage


def test_navigate_to_books(page):
    home_page = HomePage(page)
    home_page.open()
    expect(page).to_have_url("https://demowebshop.tricentis.com/")
    home_page.go_to_books()
    expect(page).to_have_url("https://demowebshop.tricentis.com/books")


def test_find_book_by_name(books_page):
    book = books_page.get_book("Computing and Internet")
    expect(book).to_have_count(1)

def test_book_price(books_page):
    price = books_page.get_book_price("Computing and Internet")
    assert price == "10.00"

def test_add_book_to_cart(books_page):
    books_page.add_book_to_cart("Computing and Internet")
    expect(books_page.cart_quantity).to_have_text("(1)")
