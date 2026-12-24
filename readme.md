# E-commerce Automation Framework (Selenium + Pytest)

A test automation framework for [automationexercise.com](https://automationexercise.com), built with Python, Selenium WebDriver and Pytest using the Page Object Model. The project is built step by step, and this README lists what is done and what is planned.

## Tech Stack

- Python, Selenium WebDriver, Pytest
- Page Object Model (POM)
- Requests (API calls for test data cleanup)
- Faker (unique test data)
- Git and GitHub (feature branches and pull requests)

## Features (done)

- **Page Object Model:** `BasePage` wraps common actions (click, type, dropdown select, text reads) with explicit waits. Page classes hold only locators and actions, and assertions live in tests
- **Page chaining:** page methods return the next page object, so tests read like the user journey
- **Pytest fixtures:** a `driver` fixture in `conftest.py` handles browser setup and teardown
- **Self-cleaning test data:** a `new_user` fixture generates a unique user, and its teardown deletes the account through the API even if the test fails
- **API client:** a small `requests`-based client (currently: delete account)
- **Command-line options:** `--browser` (chrome or firefox) and `--headless`
- **Markers:** `smoke` and `regression`, registered with strict marker checking
- **Ad handling:** Google ad domains are blocked in Chrome, and `BasePage` falls back to a JavaScript click if an element is covered
- **Test data:** a fresh, unique user is generated per run with Faker and a UUID suffix

## Current Test Coverage

| Area | Test | Markers |
|---|---|---|
| Home page | Title is correct | smoke, regression |
| Home page | Products are displayed | smoke, regression |
| Navigation | Login page opens from the header | regression |
| Signup | A new email opens the account information form | regression |
| Registration | Register a new user, verify "Logged in as", delete the account | regression |

## Project Structure

```
├── api/
│   └── api_client.py            # API calls (delete account)
├── pages/
│   ├── base_page.py             # common actions with explicit waits
│   ├── home_page.py
│   ├── login_page.py
│   ├── account_info_page.py     # registration form
│   ├── account_created_page.py
│   └── account_deleted_page.py
├── tests/
│   ├── test_home.py
│   └── test_signup.py
├── utils/
│   └── data_generator.py        # unique test user data
├── conftest.py                  # driver and new_user fixtures, CLI options
├── pytest.ini                   # markers and default options
└── requirements.txt
```

## Design Notes

- **Cleanup in fixture teardown:** the account is deleted after the test whether it passed or failed, and deleting twice is harmless
- **API results live in the body:** this site's API can return HTTP 200 while the response body carries `responseCode: 404`, so API checks must read the body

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
pytest tests/test_signup.py::test_register_and_delete_user -s   # one test, with cleanup output
```

## Roadmap

- [x] Project setup, fixtures and `conftest.py`
- [x] Page Object Model
- [x] Smoke and regression markers
- [x] Signup and full registration flow with generated test data
- [x] Automatic cleanup through a fixture and the API
- [ ] Login and logout tests (valid and invalid credentials)
- [ ] API-created users for faster UI tests (hybrid approach)
- [ ] Products, search and cart
- [ ] Checkout and payment (end-to-end)
- [ ] Data-driven and negative tests
- [ ] HTML reports with failure screenshots
- [ ] Parallel execution
- [ ] Jenkins CI pipeline
- [ ] Docker and Selenium Grid

## Author

Abhishek Kumar