"""
API (Non-UI) tests using Playwright's built-in 'request' capability.

WHY THIS MATTERS FOR THE JOB:
The JD explicitly mentions testing 'AMAT internal tools (Non-UI)'. A lot of
real-world QA work isn't clicking buttons - it's verifying that backend
APIs return correct data, correct status codes, and handle bad input
gracefully. Playwright can do this WITHOUT opening a browser at all,
which makes these tests much faster than UI tests.

We're testing against jsonplaceholder.typicode.com - a long-standing free
fake REST API built for exactly this kind of practice, no signup/API key
needed (unlike reqres.in, which now requires a paid account).

NOTE ON URL JOINING (a real gotcha worth understanding):
When you combine a base_url with a path, a path starting with "/" is
treated as ABSOLUTE and can silently drop part of your base_url.
To avoid this, we keep base_url WITHOUT a trailing path segment,
so paths like "/users/2" join correctly and predictably.
"""

import pytest
from playwright.sync_api import APIRequestContext, sync_playwright


@pytest.fixture(scope="function")
def api_context():
    """
    Similar to the 'page' fixture in conftest.py, but for API calls -
    no browser needed at all. request.new_context() gives us a way to
    send HTTP requests (GET, POST, etc.) directly.
    """
    with sync_playwright() as p:
        request_context = p.request.new_context(base_url="https://jsonplaceholder.typicode.com")
        yield request_context
        request_context.dispose()


def test_get_single_user_returns_200(api_context: APIRequestContext):
    """
    POSITIVE test: requesting a user that exists should return
    HTTP status 200 (meaning 'success') and the correct user data.

    HTTP status codes are a core concept: 200 = OK, 404 = Not Found,
    400 = Bad Request, 500 = Server Error. Every API test checks these.
    """
    response = api_context.get("/users/2")

    assert response.status == 200, f"Expected 200, got {response.status}"

    body = response.json()  # parse the JSON response into a Python dict
    assert body["id"] == 2
    assert "email" in body


def test_get_nonexistent_user_returns_404(api_context: APIRequestContext):
    """
    NEGATIVE test: requesting a user that doesn't exist should
    fail gracefully with 404, not crash or return wrong data.
    Testing failure paths is just as important as testing success paths.
    """
    response = api_context.get("/users/9999")

    assert response.status == 404, f"Expected 404, got {response.status}"


def test_create_post_returns_201(api_context: APIRequestContext):
    """
    POSITIVE test: creating a new resource via POST should return
    201 (meaning 'Created'), and the response should echo back
    the data we sent, confirming the server actually processed it.

    Note: jsonplaceholder doesn't persist this data (it's a fake API),
    but it correctly simulates the response shape a real API would give.
    """
    payload = {"title": "QA Automation", "body": "Testing AMAT role prep", "userId": 1}
    response = api_context.post("/posts", data=payload)

    assert response.status == 201, f"Expected 201, got {response.status}"

    body = response.json()
    assert body["title"] == "QA Automation"
    assert body["userId"] == 1
    assert "id" in body  # server should assign a new ID


def test_update_post_returns_200(api_context: APIRequestContext):
    """
    POSITIVE test: updating an existing resource via PUT should
    return 200 and reflect the updated fields.
    """
    payload = {"id": 1, "title": "Updated Title", "body": "Updated body", "userId": 1}
    response = api_context.put("/posts/1", data=payload)

    assert response.status == 200, f"Expected 200, got {response.status}"

    body = response.json()
    assert body["title"] == "Updated Title"
