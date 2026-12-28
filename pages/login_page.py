from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.account_info_page import AccountInfoPage


class LoginPage(BasePage):
    LOGIN_HEADING = (By.CSS_SELECTOR, ".login-form h2")
    LOGIN_EMAIL = (By.CSS_SELECTOR, "[data-qa='login-email']")
    LOGIN_PASSWORD = (By.CSS_SELECTOR, "[data-qa='login-password']")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "[data-qa='login-button']")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".login-form form p")
    SIGNUP_NAME = (By.CSS_SELECTOR, "[data-qa='signup-name']")
    SIGNUP_EMAIL = (By.CSS_SELECTOR, "[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "[data-qa='signup-button']")

    def get_login_heading(self):
        return self.get_text(self.LOGIN_HEADING)

    def get_login_error(self):
        return self.get_text(self.ERROR_MESSAGE)

    def _submit_login(self, email, password):
        self.type(self.LOGIN_EMAIL, email)
        self.type(self.LOGIN_PASSWORD, password)
        self.click(self.LOGIN_BUTTON)

    def login(self, email, password):
        # imported here to avoid a circular import with home_page.py
        from pages.home_page import HomePage

        self._submit_login(email, password)
        return HomePage(self.driver)

    def login_with_invalid_credentials(self, email, password):
        self._submit_login(email, password)
        return self  # a failed login keeps us on the login page

    def start_signup(self, name, email):
        self.type(self.SIGNUP_NAME, name)
        self.type(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BUTTON)
        return AccountInfoPage(self.driver).wait_until_loaded()