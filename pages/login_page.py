from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):

    USERNAME_INPUT = (By.ID, "username")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")
    MESSAGE = (By.ID, "flash")

    def open_login(self, base_url):
        self.open(f"{base_url}/login")

    def login(self, username, password):
        self.write(self.USERNAME_INPUT, username)
        self.write(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_message(self):
        return self.get_text(self.MESSAGE)