import pytest
from pages.login_page import LoginPage
from utils.config import BASE_URL, USERNAME, PASSWORD

def test_login_success(driver):
    login_page = LoginPage(driver)
    login_page.open_login(BASE_URL)

    login_page.login(USERNAME, PASSWORD)
    message = login_page.get_message()

    assert "You logged into a secure area!" in message

def test_login_invalid(driver):
    login_page = LoginPage(driver)
    login_page.open_login(BASE_URL)

    login_page.login("wrong_user", "wrong_pass")
    message = login_page.get_message()

    assert "Your username is invalid!" in message