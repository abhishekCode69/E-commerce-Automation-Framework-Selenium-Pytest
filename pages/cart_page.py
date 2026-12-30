from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    PRODUCT_NAMES = (By.CSS_SELECTOR, "#cart_info_table td.cart_description h4 a")
    PRICES = (By.CSS_SELECTOR, "#cart_info_table td.cart_price")
    QUANTITIES = (By.CSS_SELECTOR, "#cart_info_table td.cart_quantity")
    TOTALS = (By.CSS_SELECTOR, "#cart_info_table td.cart_total")

    def wait_until_loaded(self):
        # the URL belongs only to the cart page, so it proves we have arrived
        self.wait.until(EC.url_contains("view_cart"))
        return self

    def get_cart_items(self):
        names = self.get_texts(self.PRODUCT_NAMES)
        prices = self.get_texts(self.PRICES)
        quantities = self.get_texts(self.QUANTITIES)
        totals = self.get_texts(self.TOTALS)
        return [
            {"name": name, "price": price, "quantity": quantity, "total": total}
            for name, price, quantity, total in zip(names, prices, quantities, totals)
        ]