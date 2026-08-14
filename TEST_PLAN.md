# Test Plan — AQA Project

## 1. Objective
Verify core login functionality and user-management API behavior through
automated UI and API-level testing, with AI-assisted test case generation
and continuous integration.

## 2. Scope

### In scope
- Login flow (valid login, invalid password, locked account) — UI layer
- User CRUD operations (get, create, update) — API layer
- Automated execution on every code push (CI)

### Out of scope
- Performance/load testing
- Security/penetration testing
- Cross-browser compatibility (tests run on Chromium only)
- Mobile responsiveness

## 3. Test Approach

| Layer | Tool | What it verifies |
|---|---|---|
| UI | Playwright (Python) + Page Object Model | User-facing behavior: forms, navigation, error messages |
| API / Non-UI | Playwright's request context | Backend correctness: status codes, response payloads |
| CI | GitHub Actions | Tests pass in a clean environment on every push, not just locally |
| AI-assisted | Gemini API (LLM) | Draft test case generation from plain-English requirements, reviewed and refined by a human before inclusion |

## 4. Test Environment
- Target UI application: saucedemo.com (public demo app)
- Target API: reqres.in (public demo API)
- Browser: Chromium (headless in CI, headed optional locally)
- Language/runtime: Python 3.14, pytest, Playwright

## 5. Test Cases Summary

| ID | Title | Type | Layer |
|---|---|---|---|
| TC-01 | Successful login with valid credentials | Positive | UI |
| TC-02 | Login fails with invalid password | Negative | UI |
| TC-03 | Login blocked for locked-out account | Edge case | UI |
| TC-04 | Get single user returns 200 | Positive | API |
| TC-05 | Get nonexistent user returns 404 | Negative | API |
| TC-06 | Create user returns 201 | Positive | API |
| TC-07 | Update user returns 200 | Positive | API |

## 6. Entry / Exit Criteria
- **Entry**: code is pushed to the `main` branch
- **Exit**: all tests pass (green CI check); any failure blocks merge until investigated

## 7. Risks & Assumptions
- Assumes target public demo sites (saucedemo.com, reqres.in) remain available and stable — a real production plan would target internal, versioned environments instead
- Flaky UI tests are a known risk with browser automation; retries or explicit waits should be added if flakiness recurs
- AI-generated test cases are a starting draft, not a replacement for human review — false coverage confidence is a risk if generated cases are used unreviewed

## 8. Reporting
- Local: `pytest --html=report.html --self-contained-html`
- CI: HTML report uploaded as a GitHub Actions artifact on every run, viewable even on failed runs
