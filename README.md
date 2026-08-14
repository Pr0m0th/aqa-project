# AQA Project — Playwright Test Automation Framework

A Page-Object-Model based automated test suite for saucedemo.com, built with
Python + Playwright + pytest.

## Why this project exists
Built to demonstrate test automation framework design, functional +
negative/edge-case test coverage, and CI integration skills relevant to
QA/SDET roles.

## Project structure
```
aqa-project/
├── pages/           # Page Object classes - one per web page, encapsulates locators + actions
│   └── login_page.py
├── tests/           # Actual test cases (pytest auto-discovers test_*.py files)
│   └── test_login.py
├── conftest.py      # Shared pytest fixtures (browser setup/teardown)
├── requirements.txt # Python dependencies
└── .github/workflows/  # CI pipeline (runs tests automatically on every push)
```

## How to run this locally

You need Python 3.9+ installed. Then:

```bash
# 1. Create a virtual environment (keeps dependencies isolated per-project)
python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate

# 2. Install Python dependencies
pip install -r requirements.txt

# 3. Install the actual browser binaries Playwright controls
playwright install chromium

# 4. Run the tests
pytest tests/ -v

# 5. (Optional) generate an HTML report
pytest tests/ --html=report.html --self-contained-html
```

If everything's set up right, you should see 3 tests pass:
- test_successful_login
- test_login_with_invalid_password
- test_login_with_locked_out_user

## Status
- [x] Day 1: Framework setup, POM, functional + negative login tests
- [ ] Day 1: API-level (non-UI) tests
- [ ] Day 2: CI pipeline (GitHub Actions)
- [ ] Day 2: AI agent for auto-generating test cases
- [ ] Day 2: Test plan document
