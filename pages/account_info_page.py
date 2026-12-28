from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.account_created_page import AccountCreatedPage


class AccountInfoPage(BasePage):
    HEADING = (By.CSS_SELECTOR, ".login-form h2")

    TITLE_MR = (By.ID, "id_gender1")
    TITLE_MRS = (By.ID, "id_gender2")
    PASSWORD = (By.CSS_SELECTOR, "[data-qa='password']")
    DAY = (By.CSS_SELECTOR, "[data-qa='days']")
    MONTH = (By.CSS_SELECTOR, "[data-qa='months']")
    YEAR = (By.CSS_SELECTOR, "[data-qa='years']")
    NEWSLETTER = (By.ID, "newsletter")
    SPECIAL_OFFERS = (By.ID, "optin")

    FIRST_NAME = (By.CSS_SELECTOR, "[data-qa='first_name']")
    LAST_NAME = (By.CSS_SELECTOR, "[data-qa='last_name']")
    COMPANY = (By.CSS_SELECTOR, "[data-qa='company']")
    ADDRESS = (By.CSS_SELECTOR, "[data-qa='address']")
    ADDRESS2 = (By.CSS_SELECTOR, "[data-qa='address2']")
    COUNTRY = (By.CSS_SELECTOR, "[data-qa='country']")
    STATE = (By.CSS_SELECTOR, "[data-qa='state']")
    CITY = (By.CSS_SELECTOR, "[data-qa='city']")
    ZIPCODE = (By.CSS_SELECTOR, "[data-qa='zipcode']")
    MOBILE_NUMBER = (By.CSS_SELECTOR, "[data-qa='mobile_number']")
    CREATE_ACCOUNT_BUTTON = (By.CSS_SELECTOR, "[data-qa='create-account']")

    def wait_until_loaded(self):
        # the password field exists only on this page, so it proves we have arrived
        self.wait.until(EC.visibility_of_element_located(self.PASSWORD))
        return self

    def get_heading(self):
        return self.get_text(self.HEADING)

    def fill_account_details(self, user):
        if user["title"] == "Mr":
            self.click(self.TITLE_MR)
        else:
            self.click(self.TITLE_MRS)
        self.type(self.PASSWORD, user["password"])
        self.select_by_text(self.DAY, user["day"])
        self.select_by_text(self.MONTH, user["month"])
        self.select_by_text(self.YEAR, user["year"])
        self.click(self.NEWSLETTER)
        self.click(self.SPECIAL_OFFERS)
        return self

    def fill_address_details(self, user):
        self.type(self.FIRST_NAME, user["first_name"])
        self.type(self.LAST_NAME, user["last_name"])
        self.type(self.COMPANY, user["company"])
        self.type(self.ADDRESS, user["address"])
        self.type(self.ADDRESS2, user["address2"])
        self.select_by_text(self.COUNTRY, user["country"])
        self.type(self.STATE, user["state"])
        self.type(self.CITY, user["city"])
        self.type(self.ZIPCODE, user["zipcode"])
        self.type(self.MOBILE_NUMBER, user["mobile_number"])
        return self

    def create_account(self, user):
        self.fill_account_details(user)
        self.fill_address_details(user)
        self.click(self.CREATE_ACCOUNT_BUTTON)
        return AccountCreatedPage(self.driver)