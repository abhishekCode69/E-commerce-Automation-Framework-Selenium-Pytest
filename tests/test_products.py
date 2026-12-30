import pytest

from pages.home_page import HomePage


@pytest.mark.regression
def test_search_returns_matching_product(driver):
    term = "Blue Top"

    products_page = HomePage(driver).open().go_to_products().search(term)
    names = products_page.get_product_names()

    assert any(term.lower() in name.lower() for name in names), (
        f"No result matched '{term}'. Results: {names}"
    )