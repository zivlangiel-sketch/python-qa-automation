from playwright.sync_api import Page, expect

HTML = """
<section id="open-tickets">
    <h2>Open tickets</h2>
    <article class="ticket">
        <h3 class="title">Login failure</h3>
        <div class="details">
            <span class="owner">Maya</span>
            <span class="priority">High</span>
        </div>
    </article>
    <article class="ticket">
        <h3 class="title">Export failure</h3>
        <div class="details">
            <span class="owner">Noa</span>
            <span class="priority">Medium</span>
        </div>
    </article>
</section>
<section id="closed-tickets">
    <h2>Closed tickets</h2>
    <article class="ticket">
        <h3 class="title">Login failure</h3>
        <div class="details">
            <span class="owner">Ron</span>
            <span class="priority">Low</span>
        </div>
    </article>
</section>
"""


def test_open_ticket_owner(page: Page):
    page.set_content(HTML)

    # TODO: Locate only the owner of the open Login failure ticket.
    # Before each locator operation, predict what it matches and how many.
    open_tickets = page.locator("#open-tickets")
    open_ticket = open_tickets.locator(".ticket")
    login_failure = open_ticket.filter(has_text="Login failure")
    ticket_owner = login_failure.locator(".owner")

    # Do not change the verification below.
    assert ticket_owner is not None, "Complete the TODO first."
    expect(ticket_owner).to_have_count(1)
    expect(ticket_owner).to_have_text("Maya")
