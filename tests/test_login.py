import pytest
from pages.login_page import LoginPage


def test_valid_login(page):
    # Setup
    login_page = LoginPage(page)

    # Act
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    # Assert
    assert page.url == "https://www.saucedemo.com/inventory.html"