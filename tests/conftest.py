from data.data import URL, AuthData
from helpers.webdriver_factory import WebdriverFactory, pytest_addoption
import pytest

@pytest.fixture
def driver(request):
    browser_name = request.config.getoption("--browser")
    driver = WebdriverFactory.choose_webdriver(browser_name)
    driver.get(URL.stellar_burgers)
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def auth_driver(driver):
    from pages.authorization_page import AuthorizationPage
    auth_page = AuthorizationPage(driver)
    auth_page.navigate_to_authorization()
    auth_page.wait_button_auth()
    auth_page.login(AuthData.login, AuthData.password)
    yield driver

@pytest.fixture
def main_page(driver):
    from pages.main_page import MainPage
    return MainPage(driver)

@pytest.fixture
def auth_main_page(auth_driver):
    from pages.main_page import MainPage
    return MainPage(auth_driver)

@pytest.fixture
def feed_order_page(driver):
    from pages.feed_order_page import FeedOrderPage
    return FeedOrderPage(driver)
