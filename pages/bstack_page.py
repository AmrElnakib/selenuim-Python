from playwright.sync_api import Page

class BStackDemoPage:
    def __init__(self, page: Page):
        self.page = page
        self.signin_link = page.locator("#signin")
        self.username_input = page.locator("#username input")
        self.password_input = page.locator("#password input")
        self.login_button = page.locator("#login-btn")
        self.item_name = page.locator(".shelf-item__title").first

    def navigate(self):
        self.implicitly_wait(10)

        self.page.goto("https://www.bstackdemo.com/")

    def login(self, user, pwd):
        self.signin_link.click()
        # For bstackdemo, you have to click then type or press 'Enter'
        # because the fields are custom dropdown-styled inputs
        self.username_input.fill(user)
        self.page.keyboard.press("Enter")
        self.password_input.fill(pwd)
        self.page.keyboard.press("Enter")
        self.login_button.click()