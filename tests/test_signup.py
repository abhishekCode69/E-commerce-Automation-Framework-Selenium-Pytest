import pytest

from pages.home_page import HomePage
from utils.data_generator import generate_user


@pytest.mark.regression
def test_signup_with_new_email_opens_account_form(driver):
    user = generate_user()

    login_page = HomePage(driver).open().go_to_login()
    account_page = login_page.start_signup(user["name"], user["email"])

    assert "ENTER ACCOUNT INFORMATION" in account_page.get_heading().upper()


@pytest.mark.regression
def test_register_and_delete_user(driver, new_user):
    user = new_user

    account_page = (
        HomePage(driver)
        .open()
        .go_to_login()
        .start_signup(user["name"], user["email"])
    )
    created_page = account_page.create_account(user)
    assert "ACCOUNT CREATED" in created_page.get_heading().upper()
  
#   Forced failure Test:
#   assert False, "forcing a failure to test cleanup"

    home = created_page.click_continue()
    assert user["name"].lower() in home.get_logged_in_text().lower()

    deleted_page = home.delete_account()
    assert "ACCOUNT DELETED" in deleted_page.get_heading().upper()
    deleted_page.click_continue()