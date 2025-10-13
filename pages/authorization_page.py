from pages.base_page import BasePage
from locators.authorization_page_locators import AuthorizationPageLocators
from data.data import URL

class AuthorizationPage(BasePage):
    def navigate_to_authorization(self):
        self.navigate_to(URL.stellar_burgers_auth)

    def login(self, email, password):
        self.navigate_to_authorization()
        self.send_keys_field(AuthorizationPageLocators.login_field, email)
        self.send_keys_field(AuthorizationPageLocators.password_field, password)
        self.safe_click(AuthorizationPageLocators.button_auth)

    def wait_button_auth(self):
        self.wait_element(AuthorizationPageLocators.button_auth)