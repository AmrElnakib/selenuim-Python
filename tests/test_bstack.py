import pytest
from driver import driver

from pages.bstack_page import BStackDemoPage


def test_login_and_view_products(page):
    bstack = BStackDemoPage(page)
    driver.implicitly_wait(10)
    # Act
    bstack.navigate()
    bstack.login("demouser", "testingisfun99")  # Demo credentials

    # Assert
    assert bstack.item_name.is_visible()
    print(f"First product found: {bstack.item_name.text_content()}")