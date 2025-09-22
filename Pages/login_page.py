from selenium.webdriver.common.by import By
from Pages.base_page import BasePage
from Pages.home_page import HomePage


class LoginPage(BasePage):
    email_address_field = (By.NAME, "auth-username")
    password_field = (By.NAME, "auth-password")
    login_button = (By.XPATH, "//button[@type='submit']")

    def __init__(self, driver):
        super().__init__(driver)

    def set_email_address(self, email_address):
        self.set(self.email_address_field, email_address)

    def set_password(self, password):
        self.set(self.password_field, password)

    def click_login_button(self):
        self.click(self.login_button)
        return HomePage(self.driver)

    def log_into_application(self, email, password):
        self.set_email_address(email)
        self.set_password(password)
        self.click_login_button()