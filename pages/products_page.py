from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from pages.cart_page import CartPage


class ProductsPage(BasePage):
    SEARCH_INPUT = (By.ID, "search_product")
    SEARCH_BUTTON = (By.ID, "submit_search")
    PRODUCT_NAMES = (By.CSS_SELECTOR, ".features_items .productinfo p")
    FIRST_ADD_TO_CART = (By.CSS_SELECTOR, ".features_items .add-to-cart")
    CART_POPUP = (By.ID, "cartModal")
    VIEW_CART_LINK = (By.CSS_SELECTOR, "#cartModal a[href='/view_cart']")

    def wait_until_loaded(self):
        # the search box exists only on the products page
        self.wait.until(EC.visibility_of_element_located(self.SEARCH_INPUT))
        return self

    def search(self, term):
        # take a product from the current page, so we can tell when it has been replaced
        old_product = self.wait.until(
            EC.presence_of_element_located(self.PRODUCT_NAMES)
        )
        self.type(self.SEARCH_INPUT, term)
        self.click(self.SEARCH_BUTTON)
        self.wait.until(EC.staleness_of(old_product))
        return self

    def get_product_names(self):
        return self.get_texts(self.PRODUCT_NAMES)

    def get_first_product_name(self):
        return self.get_text(self.PRODUCT_NAMES)

    def add_first_product_to_cart(self):
        self.click(self.FIRST_ADD_TO_CART)
        # the confirmation popup appearing proves the product was added
        self.wait.until(EC.visibility_of_element_located(self.CART_POPUP))
        return self

    def view_cart(self):
        self.click(self.VIEW_CART_LINK)
        return CartPage(self.driver).wait_until_loaded()