from Pages.home_page import HomePage
from Pages.login_page import LoginPage
from Tests.base_test import BaseTest


class TestLogout(BaseTest):

    def test_logout(self):
        homepage = HomePage(self.driver)
        homepage.click_logout_option()
        return LoginPage(self.driver)
