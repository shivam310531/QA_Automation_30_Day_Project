from config import BASE_URL
class LoginPage:
    def __init__(self, page):
        self.page =page
        self.username = page.locator("#username")
        self.password = page.locator("#password")
        self.login_button = page.locator("button[type='submit']")

    def enter_username(self,username):
        self.username.fill(username)

    def enter_password(self, password):
        self.password.fill(password)

    def click_login(self):
        self.login_button.click()

    def get_success_message(self):
        return self.page.locator("#flash").inner_text()

    def open_login_page(self):
        self.page.goto(f"{BASE_URL}/login")