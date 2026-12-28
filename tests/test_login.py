import pytest

from pages.home_page import HomePage
from utils.data_generator import generate_user

@pytest.mark.smoke
@pytest.mark.regression
def test_login_with_valid_credentials(driver, api_user):
    home = (
        HomePage(driver)
        .open()
        .go_to_login()
        .login(api_user["email"], api_user["password"])
    )

    assert api_user["name"].lower() in home.get_logged_in_text().lower()


@pytest.mark.regression
def test_logout_returns_to_login_page(driver, api_user):
    login_page = (
        HomePage(driver)
        .open()
        .go_to_login()
        .login(api_user["email"], api_user["password"])
        .logout()
    )

    assert login_page.get_login_heading() == "Login to your account"
@pytest.mark.regression
def test_login_with_unregistered_email_shows_error(driver):
    stranger = generate_user()  # a unique email that has no account

    login_page = (
        HomePage(driver)
        .open()
        .go_to_login()
        .login_with_invalid_credentials(stranger["email"], stranger["password"])
    )

    assert login_page.get_login_error() == "Your email or password is incorrect!"


@pytest.mark.regression
def test_login_with_wrong_password_shows_error(driver, api_user):
    login_page = (
        HomePage(driver)
        .open()
        .go_to_login()
        .login_with_invalid_credentials(api_user["email"], "WrongPass@123")
    )

    assert login_page.get_login_error() == "Your email or password is incorrect!"