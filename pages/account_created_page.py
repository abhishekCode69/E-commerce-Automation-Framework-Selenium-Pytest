from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountCreatedPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "[data-qa='account-created']")

    def get_heading(self):
        return self.get_text(self.HEADING)