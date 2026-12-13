import pytest

from pages.home_page import HomePage
from utils.data_generator import  generate_user

@pytest.mark.regression 
def test_signup_with_new_email_opens_account_form(driver):
    user = generate_user()
    
    login_page = HomePage(driver).open().go_to_login()
    account_page = login_page.start_signup(user["name"], user["email"])
    
    assert "ENTER ACCOUNT INFORMATION" in account_page.get_heading().upper()
    
@pytest.mark.regression
def test_register_new_user(driver):
    user = generate_user()

    account_page = (
        HomePage(driver)
        .open()
        .go_to_login()
        .start_signup(user["name"], user["email"])
    )
    created_page = account_page.create_account(user)

    assert "ACCOUNT CREATED" in created_page.get_heading().upper()