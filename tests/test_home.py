import pytest

from pages.home_page import HomePage


@pytest.mark.smoke
@pytest.mark.regression
def test_home_page_title(driver):
    home = HomePage(driver).open()
    assert home.is_title_containing("Automation Exercise")


@pytest.mark.smoke
@pytest.mark.regression
def test_products_are_displayed(driver):
    home = HomePage(driver).open()
    assert len(home.get_product_names()) > 0


@pytest.mark.regression
def test_login_page_opens(driver):
    login_page = HomePage(driver).open().go_to_login()
    assert login_page.get_login_heading() == "Login to your account"