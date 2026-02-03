from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self._username = page.locator("#user-name")
        self._password = page.locator("#password")
        self._login_btn = page.locator("#login-button")

    def load(self):
        self.page.goto("https://www.saucedemo.com/")

    def login(self, user: str, password: str):
        self._username.fill(user)
        self._password.fill(password)
        self._login_btn.click()