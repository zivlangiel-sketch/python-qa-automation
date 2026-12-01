# Avoid long CSS/XPath chains and unnecessary positional selectors.
#
# --- ACTIONS ------------------------------------------------
# element.fill("text")                        # Replace input text
# element.click()                             # Click
# element.dblclick()                          # Double-click
# element.click(button="right")               # Right-click
# element.clear()                             # Clear input
# element.press("Enter")                      # Press key
# element.press_sequentially("text")           # Type character by character
# element.hover()                             # Hover
# element.check()                             # Check checkbox/radio
# element.uncheck()                           # Uncheck checkbox
# element.select_option("value")               # Select HTML <select> option
# element.focus()                             # Focus
# element.blur()                              # Remove focus
# element.scroll_into_view_if_needed()        # Scroll to element
# element.set_input_files("file.pdf")          # Upload file
# element.drag_to(target)                     # Drag and drop
# element.tap()                               # Tap (touch-enabled context)
#
# --- MULTIPLE MATCHES ---------------------------------------
# items = page.locator('[data-test="inventory-item"]')
# A Locator is a search rule, not a Python list or a single element.
# The same data-test value can match many separate HTML elements.
# items.first                                 # First match (property)
# items.last                                  # Last match (property)
# items.nth(0)                                # First match (zero-based)
# items.nth(1)                                # Second match
# items.count()                               # Number of matches now
# items.all()                                 # Python list of Locators
# items.all_text_contents()                   # List of textContent values
# items.all_inner_texts()                     # List of innerText values
# count() and all() do not wait for matching elements to appear.
# Single-element operations can fail if multiple elements match.
#
# --- ASSERTIONS: SINGLE ELEMENT -----------------------------
# expect(element).to_be_visible()             # Visible
# expect(element).to_be_hidden()              # Hidden or absent
# expect(element).to_be_attached()            # Attached to DOM
# expect(element).to_have_text("Text")        # Exact text (normalized whitespace)
# expect(element).to_contain_text("Text")     # Partial text
# expect(element).to_have_value("Value")      # Input value
# expect(element).to_be_enabled()             # Enabled
# expect(element).to_be_disabled()            # Disabled
# expect(element).to_be_checked()             # Checked
# expect(element).not_to_be_checked()         # Not checked
#
# --- ASSERTIONS: MULTIPLE MATCHES ---------------------------
# expect(items.first).to_be_visible()         # First match is visible
# expect(items.last).to_be_visible()          # Last match is visible
# expect(items).to_have_count(6)               # Exactly 6 matches
# expect(items).not_to_have_count(0)           # At least 1 match (not visibility)
# expect(items).to_have_text(["A", "B"])      # Exact ordered text list
# Use an exact count only when the requirement specifies it.
# expect() retries supported assertions until success or timeout.
#
# # ============================================================
# #                  FILTERING & CHAINING
# # ============================================================
#
# # -------------------- FILTERING -----------------------------
#
# # Filter by partial text:
# # items.filter(has_text="Product name")
#
# # Filter by an exact inner element:
# # items.filter(has=page.get_by_text("Product name", exact=True))
#
# # Filter by missing text:
# # items.filter(has_not_text="Out of stock")
#
# # -------------------- CHAINING ------------------------------
#
# # Locate all containers:
# # items = page.locator('[data-test="item"]')
#
# # Filter the desired container:
# # item = items.filter(has_text="Product name")
#
# # Locate elements INSIDE the container:
# # button = item.get_by_role("button", name="Add to cart")
# # price = item.locator('[data-test="price"]')
#
# # Perform actions:
# # button.click()
#
# # Validate inner elements:
# # expect(price).to_be_visible()
# # expect(price).to_have_text("$29.99")
#
# # -------------------- EXTRACTING DATA -----------------------
#
# # element.inner_text()           # Rendered text (innerText)
# # element.text_content()         # DOM text
# # element.input_value()          # Current input value
# # element.get_attribute("id")    # HTML attribute
# # elements.all_inner_texts()     # List of innerText values
# # elements.all_text_contents()   # List of textContent values
# # elements.count()               # Number of matches
#
# # -------------------- DEBUGGING -----------------------------
#
# # page.pause()                   # Pause test / Inspector
# # print(element.inner_text())    # Print actual text
#
# # Find locators using Codegen:
# # python -m playwright codegen https://www.saucedemo.com/
#
# # Run a specific test:
# # python -m pytest tests/test_saucedemo.py::test_valid_login -v --headed
#
# # Run with console output:
# # python -m pytest tests/test_saucedemo.py -v -s
#
# # Enable debug mode (PowerShell):
# # $env:PWDEBUG = "1"
#
# # Disable debug mode (PowerShell):
# # Remove-Item Env:PWDEBUG
#
# # -------------------- BEST PRACTICES ------------------------
# # 1. Prefer a stable, unique locator when available.
# # 2. Use filter() to narrow down matching elements.
# # 3. Use chaining to locate elements inside a container.
# # 4. has_text searches the text of the entire container.
# # 5. has_text with a string performs a substring match.
# # 6. Avoid nth() unless the position is meaningful.
# # 7. Prefer expect() for auto-retrying UI assertions.
# # 8. Locator objects can match multiple elements.
# # 9. Centralize reusable selectors.
# # 10. Remove page.pause() before regression runs.
# # 11. Verify actual error text against requirements.
# # 12. Do not confuse an existing element with a visible one.
# --- PAGE ---------------------------------------------------
# page.goto("https://example.com")             # Navigate
# page.reload()                               # Reload
# page.go_back()                              # Back
# page.go_forward()                           # Forward
# page.url                                    # Current URL
# page.title()                                # Current document title
# page.screenshot(path="screen.png")          # Screenshot
# expect(page).to_have_title("Title")          # Validate title
# expect(page).to_have_url("https://example.com/")
#
# --- INSPECTOR / DEBUGGING ----------------------------------
# page.pause()                                # Pause at desired point
# In Inspector: Pick Locator -> click element -> copy locator.
# Review uniqueness and stability before using the suggestion.
# Remove page.pause() before normal automated runs.
#
# --- TERMINAL (POWERSHELL) ----------------------------------
# python -m pip install pytest-playwright
# python -m playwright install chromium
# python -m playwright --version
# python -m playwright codegen https://www.saucedemo.com/
# python -m pytest tests/test_saucedemo.py -v --headed
# python -m pytest tests/test_saucedemo.py::test_valid_login -v --headed
# python -m pytest tests/test_saucedemo.py -v
# python -m pytest -v
#
# Debug mode:
# $env:PWDEBUG = "1"
# python -m pytest tests/test_saucedemo.py::test_valid_login -v --headed
# Remove-Item Env:PWDEBUG
#
# --- RULES OF THUMB -----------------------------------------
# 1. Prefer semantic locators or stable test IDs.
# 2. Use a fresh page fixture for each test; navigate as needed.
# 3. Avoid hard-coded sleep(); use Playwright auto-waiting and expect().
# 4. Validate the business outcome, not just successful clicks.
# 5. Keep tests independent and remove temporary debug statements.
# 6. first/last are properties; nth() is a method.
# 7. A visible first match proves at least one visible item,
#    not that every item is visible or correct.
# 8. A count of matching elements does not prove visibility.
#
# Official references:
# https://playwright.dev/python/docs/locators
# https://playwright.dev/python/docs/actionability
# https://playwright.dev/python/docs/test-assertions
# https://playwright.dev/python/docs/codegen
