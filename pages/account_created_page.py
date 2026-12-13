from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class AccountCreatedPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "[data-qa='account-created']")
    CONTINUE_BUTTON = (By.CSS_SELECTOR, "[data-qa='continue-button']")

    def get_heading(self):
        return self.get_text(self.HEADING)

    def click_continue(self):
        # imported here to avoid a circular import with home_page.py
        from pages.home_page import HomePage

        self.click(self.CONTINUE_BUTTON)
        return HomePage(self.driver)