"""
Test cases for login functionality.

NAMING RULE: pytest auto-discovers any file starting with test_ , and
any function inside it starting with test_ . That's how it knows what to run.

We import LoginPage from our pages/ folder - this is POM in action.
"""

import sys
import os
# This line lets Python find the pages/ folder from inside tests/
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pages.login_page import LoginPage


def test_successful_login(page):
    """
    POSITIVE test case: valid credentials should log the user in
    and take them to the inventory (products) page.

    'page' here is the fixture we defined in conftest.py - pytest
    automatically injects it because the parameter name matches.
    """
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")

    # ASSERTION: we EXPECT the URL to now contain 'inventory.html'.
    # If it doesn't, the test fails and pytest tells us exactly what
    # was expected vs what actually happened.
    assert "inventory.html" in page.url, "Expected to land on inventory page after login"


def test_login_with_invalid_password(page):
    """
    NEGATIVE test case: wrong password should show an error,
    NOT log the user in. Negative tests matter as much as positive
    ones - the JD explicitly calls out writing both.
    """
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "wrong_password")

    error_text = login_page.get_error_text()
    assert "do not match" in error_text.lower(), f"Unexpected error message: {error_text}"


def test_login_with_locked_out_user(page):
    """
    EDGE CASE: SauceDemo has a deliberately 'locked out' test user.
    Real-world test design means covering these documented edge cases,
    not just the obvious happy path.
    """
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("locked_out_user", "secret_sauce")

    error_text = login_page.get_error_text()
    assert "locked out" in error_text.lower(), f"Unexpected error message: {error_text}"
