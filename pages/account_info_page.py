from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountInfoPage(BasePage):
    HEADING = (By.CSS_SELECTOR,".login-form h2")
    
    def get_heading (self):
        return self.get_text(self.HEADING)