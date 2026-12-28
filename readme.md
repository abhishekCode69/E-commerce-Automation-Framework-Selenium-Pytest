# E-commerce Automation Framework (Selenium + Pytest)

A test automation framework for [automationexercise.com](https://automationexercise.com), built with Python, Selenium WebDriver and Pytest using the Page Object Model. The project is built step by step, and this README lists what is done and what is planned.

## Tech Stack

- Python, Selenium WebDriver, Pytest
- Page Object Model (POM)
- Requests (API calls for test data setup and cleanup)
- Faker (unique test data)
- Git and GitHub (feature branches and pull requests)

## Features (done)

- **Page Object Model:** `BasePage` wraps common actions (click, type, dropdown select, text reads) with explicit waits. Page classes hold only locators and actions, and assertions live in tests
- **Page chaining:** page methods return the page the user lands on, so tests read like the user journey
- **Hybrid tests (API + UI):** an `api_user` fixture creates a user through the API in about a second, the test exercises the feature through the UI, and teardown deletes the user through the API
- **Self-cleaning test data:** the `new_user` and `api_user` fixtures delete the account in teardown even if the test fails
- **API client:** a small `requests`-based client (create account, delete account)
- **Positive and negative tests:** valid login, logout, unregistered email and wrong password
- **Stable page transitions:** page objects wait for an element unique to the destination page (`wait_until_loaded`), which removed a stale-element flake
- **Command-line options:** `--browser` (chrome or firefox) and `--headless`
- **Markers:** `smoke` and `regression`, registered with strict marker checking
- **Ad handling:** Google ad domains are blocked in Chrome, and `BasePage` falls back to a JavaScript click if an element is covered
- **Test data:** a fresh, unique user is generated per run with Faker and a UUID suffix

## Current Test Coverage (9 tests)

| Area | Test | Markers |
|---|---|---|
| Home page | Title is correct | smoke, regression |
| Home page | Products are displayed | smoke, regression |
| Navigation | Login page opens from the header | regression |
| Login | Valid login shows "Logged in as" | smoke, regression |
| Login | Logout returns to the login page | regression |
| Login | Unregistered email shows an error | regression |
| Login | Wrong password shows an error | regression |
| Signup | A new email opens the account information form | regression |
| Registration | Register a new user, verify "Logged in as", delete the account | regression |

## Project Structure

```
├── api/
│   └── api_client.py            # API calls (create and delete account)
├── pages/
│   ├── base_page.py             # common actions with explicit waits
│   ├── home_page.py
│   ├── login_page.py
│   ├── account_info_page.py     # registration form
│   ├── account_created_page.py
│   └── account_deleted_page.py
├── tests/
│   ├── test_home.py
│   ├── test_login.py
│   └── test_signup.py
├── utils/
│   └── data_generator.py        # unique test user data
├── conftest.py                  # driver, new_user and api_user fixtures, CLI options
├── pytest.ini                   # markers and default options
└── requirements.txt
```

## Design Notes

- **Cleanup in fixture teardown:** accounts are deleted after the test whether it passed or failed, and deleting twice is harmless
- **API results live in the body:** this site's API can return HTTP 200 while the response body carries `responseCode: 404`, so API checks read the body
- **Wait for the destination page:** after a click that navigates, page objects wait for an element that exists only on the new page, because a locator shared by both pages can match the old page and go stale
- **Success and failure are separate page methods:** a successful login returns `HomePage`, while a failed login stays on `LoginPage`

## Setup

```bash
git clone https://github.com/abhishekCode69/E-commerce-Automation-Framework-Selenium-Pytest.git
cd E-commerce-Automation-Framework-Selenium-Pytest

python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Mac/Linux

pip install -r requirements.txt
```

## Run Tests

```bash
pytest                        # all tests
pytest -m smoke               # smoke tests only
pytest -m regression          # regression tests only
pytest --headless             # no browser window
pytest --browser firefox      # run on Firefox (ad blocking is Chrome only)
pytest tests/test_login.py -s # one file, with cleanup output
```

## Roadmap

- [x] Project