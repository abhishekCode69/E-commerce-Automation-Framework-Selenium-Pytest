from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.login_page import LoginPage


class HomePage(BasePage):
    URL = "https://automationexercise.com"
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")

    def open(self):
        self.driver.get(self.URL)
        return self

    def get_product_names(self):
        return self.get_texts(self.PRODUCT_NAMES)

    def go_to_login(self):
        self.click(self.LOGIN_LINK)
        return LoginPage(self.driver)