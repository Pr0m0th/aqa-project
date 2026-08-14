"""
conftest.py is a SPECIAL filename pytest recognizes automatically.
Anything defined here (called a "fixture") is available to every test file
without needing to import it manually.

WHY: without this, every single test would need to write:
    browser = playwright.chromium.launch()
    page = browser.new_page()
    ...and then close it afterwards.
That's repetitive and error-prone. We do it ONCE here.
"""

import pytest
from playwright.sync_api import sync_playwright


@pytest.fixture(scope="function")  # "function" = fresh browser page for EVERY test
def page():
    """
    Provides a clean browser page to any test that asks for it.
    The 'yield' keyword means: give the test this page, let it run,
    THEN (after the test finishes) run the cleanup code below the yield.
    This guarantees browsers get closed even if a test fails.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # headless = no visible window, faster for CI
        context = browser.new_context()
        page = context.new_page()
        yield page  # <-- test runs here
        context.close()
        browser.close()
