from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Parent of all pages: contains all common browser actions."""

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            element.click()
        except ElementClickInterceptedException:
            # something (like an ad) covers the element, so click via JavaScript
            self.driver.execute_script("arguments[0].click();", element)

    def type(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def select_by_text(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        Select(element).select_by_visible_text(text)

    def get_text(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator)).text

    def get_texts(self, locator):
        self.wait.until(EC.presence_of_all_elements_located(locator))
        return [element.text for element in self.driver.find_elements(*locator)]

    def is_visible(self, locator):
        try:
            self.wait.until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def is_title_containing(self, text):
        try:
            self.wait.until(EC.title_contains(text))
            return True
        except Exception:
            return False