from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.account_info_page import AccountInfoPage


class LoginPage(BasePage):
    LOGIN_HEADING = (By.CSS_SELECTOR, ".login-form h2")
    SIGNUP_NAME = (By.CSS_SELECTOR, "[data-qa='signup-name']")
    SIGNUP_EMAIL = (By.CSS_SELECTOR, "[data-qa='signup-email']")
    SIGNUP_BUTTON = (By.CSS_SELECTOR, "[data-qa='signup-button']")

    def get_login_heading(self):
        return self.get_text(self.LOGIN_HEADING)
    
    def start_signup(self, name, email):
        self.type(self.SIGNUP_NAME, name)
        self.type(self.SIGNUP_EMAIL, email)
        self.click(self.SIGNUP_BUTTON)
        return AccountInfoPage(self.driver)