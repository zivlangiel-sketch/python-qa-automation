from playwright.sync_api import Page, Locator


HTML = """
<table id="users">
    <tbody>
        <tr class="user">
            <td class="name">Daniel</td>
            <td class="email">daniel@example.com</td>
            <td class="role">Admin</td>
        </tr>
        <tr class="user">
            <td class="name">Dana</td>
            <td class="email">dana@example.com</td>
            <td class="role">Viewer</td>
        </tr>
        <tr class="user">
            <td class="name">Ron</td>
            <td class="email">ron@example.com</td>
            <td class="role">Admin</td>
        </tr>
    </tbody>
</table>
<span id="badge">6</span>
"""


def probe(name: str, locator: Locator):
    locator.highlight()
    print(f"{name}: count={locator.count()} texts={locator.all_inner_texts()}")


def test_locator_lab(page: Page):
    page.set_content(HTML)
    rows = page.locator("#users").locator("tr.user")
    probe("rows", rows)
    daniel = rows.filter(has_text="Daniel")
    probe("daniel", daniel)
    dan = rows.filter(has_text="Dan")
    probe("dan", dan)
    email = daniel.locator(".email")
    probe("email", email)
    emails = rows.locator(".email")
    probe("emails", emails)
    email_filter = daniel.filter(has_text="Email")
    probe("email_filter", email_filter)
