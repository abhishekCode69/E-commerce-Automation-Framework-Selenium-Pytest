from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    LOGIN_HEADING = (By.CSS_SELECTOR, ".login-form h2")

    def get_login_heading(self):
        return self.get_text(self.LOGIN_HEADING)