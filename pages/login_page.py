"""
Page Object for the SauceDemo login page (https://www.saucedemo.com).

WHY THIS FILE EXISTS:
Instead of every test file typing out "find the username field, type into it,
find the password field..." over and over, we do it ONCE here. Tests just
call simple methods like login_page.login("user", "pass").

If the website changes its HTML tomorrow, you fix ONE file (this one),
not every test that touches the login page.
"""

from playwright.sync_api import Page  # Page = a browser tab, controlled by our code


class LoginPage:
    def __init__(self, page: Page):
        # We store the Playwright "page" object so every method below can use it.
        # This is standard Python: __init__ runs when we create a LoginPage(page).
        self.page = page
        self.url = "https://www.saucedemo.com"

        # LOCATORS: these are just "addresses" telling Playwright where an element is
        # on the page. We find them using the element's HTML id/name attribute.
        # (You'd get these by right-click -> Inspect on the real website.)
        self.username_input = page.locator("#user-name")
        self.password_input = page.locator("#password")
        self.login_button = page.locator("#login-button")
        self.error_message = page.locator("[data-test='error']")

    def goto(self):
        """Navigate the browser to the login page."""
        self.page.goto(self.url)

    def login(self, username: str, password: str):
        """
        Fill in credentials and submit the login form.
        This ONE method is what every test will call - they don't need to
        know HOW login works internally, just that this method does it.
        """
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def get_error_text(self) -> str:
        """Return the error banner text (used when testing invalid logins)."""
        return self.error_message.inner_text()
