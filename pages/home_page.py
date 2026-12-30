from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.account_deleted_page import AccountDeletedPage


class HomePage(BasePage):
    URL = "https://automationexercise.com"
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    LOGOUT_LINK = (By.CSS_SELECTOR, "a[href='/logout']")
    PRODUCTS_LINK = (By.CSS_SELECTOR, "a[href='/products']")
    LOGGED_IN_AS = (By.XPATH, "//a[contains(., 'Logged in as')]")
    DELETE_ACCOUNT_LINK = (By.CSS_SELECTOR, "a[href='/delete_account']")

    def open(self):
        self.driver.get(self.URL)
        return self

    def get_product_names(self):
        return self.get_texts(self.PRODUCT_NAMES)

    def go_to_login(self):
        self.click(self.LOGIN_LINK)
        return LoginPage(self.driver)

    def go_to_products(self):
        self.click(self.PRODUCTS_LINK)
        return ProductsPage(self.driver).wait_until_loaded()

    def get_logged_in_text(self):
        return self.get_text(self.LOGGED_IN_AS)

    def logout(self):
        self.click(self.LOGOUT_LINK)
        return LoginPage(self.driver)

    def delete_account(self):
        self.click(self.DELETE_ACCOUNT_LINK)
        return AccountDeletedPage(self.driver)