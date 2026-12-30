import pytest

from pages.home_page import HomePage
from utils.helpers import parse_price


@pytest.mark.smoke
@pytest.mark.regression
def test_added_product_appears_in_cart(driver):
    products_page = HomePage(driver).open().go_to_products()
    product_name = products_page.get_first_product_name()

    cart_page = products_page.add_first_product_to_cart().view_cart()
    items = cart_page.get_cart_items()

    assert len(items) == 1, f"Cart items: {items}"
    item = items[0]
    assert item["name"] == product_name
    assert item["quantity"] == "1"
    assert parse_price(item["total"]) == parse_price(item["price"]) * int(item["quantity"])