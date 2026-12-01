from playwright.sync_api import Page, expect
HTML = """
<section class="team">
    <h2>QA Team</h2>
    <div class="members">
        <article class="member">
            <h3 class="name">Dana</h3>
            <span class="role">Admin</span>
            <span class="email">dana@example.com</span>
        </article>
        <article class="member">
            <h3 class="name">Daniel</h3>
            <span class="role">Viewer</span>
            <span class="email">daniel@example.com</span>
        </article>
        <article class="member">
            <h3 class="name">Ron</h3>
            <span class="role">Admin</span>
            <span class="email">ron@example.com</span>
        </article>
    </div>
    <span id="admin-badge">2</span>
</section>"""
# TODO: Locate the email elements of both Admin members, in DOM order.
def test_admin_emails(page: Page):
    page.set_content(HTML)
    team = page.locator(".team")
    members = team.locator(".member")
    admin_members = members.filter(has_text="admin")
    admin_emails = admin_members.locator(".email")

    # Do not change the verification below.
    assert admin_emails is not None, "Complete the TODO first."
    expect(admin_emails).to_have_count(2)
    expect(admin_emails).to_have_text(["dana@example.com", "ron@example.com"])

def test_admin_badge(page: Page):
    page.set_content(HTML)
    counter = page.locator("#admin-badge")
    expect(counter).to_have_count(1)
    expect(counter).to_have_text("2")

    # TODO: Locate the badge and verify that it displays the number 2.
    # Write the assertion yourself; do not confuse element count and text.
