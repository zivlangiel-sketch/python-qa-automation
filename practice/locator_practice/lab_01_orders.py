from playwright.sync_api import Page, expect

HTML = """
<div class="orders-list">
    <div class="order">
        <h2 class="order-id">Order 101</h2>
        <div class="details">
            <p class="status">Completed</p>
            <p class="total">$150</p>
        </div>
    </div>
    <div class="order">
        <h2 class="order-id">Order 102</h2>
        <div class="details">
            <p class="status">Pending</p>
            <p class="total">$250</p>
        </div>
    </div>
</div>
"""


def test_order_total(page: Page):
    page.set_content(HTML)

    # TODO: Locate only the total element of Order 102.
    # Before each locator operation, predict what it matches and how many.
    orders_list = page.locator(".orders-list")
    order = orders_list.locator(".order")
    order_102 = order.filter(has_text="102")
    order_total = order_102.locator(".total")

    # Do not change the verification below.
    assert order_total is not None, "Complete the TODO first."
    expect(order_total).to_have_count(1)
    expect(order_total).to_have_text("$250")
