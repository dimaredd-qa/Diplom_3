import  allure
from selenium.common import TimeoutException, ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from seletools.actions import drag_and_drop

class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Клик по элементу')
    def click_element(self, locator):
        WebDriverWait(self.driver, 25).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.find_element(*locator).click()

    @allure.step('Переход по url')
    def navigate_to(self, url):
        self.driver.get(url)

    @allure.step('проверка url')
    def check_current_url(self, expected_url):
        return self.driver.current_url == expected_url

    @allure.step('Ожидание видимости элемента')
    def wait_element(self, locator):
        WebDriverWait(self.driver, 30).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    @allure.step('Ожидание исчезновения элемента')
    def wait_element_close(self, locator):
        try:
            WebDriverWait(self.driver, 15).until_not(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    @allure.step('Перетащить элемент')
    def drag_and_drop_element(self, source, target):
        drag_and_drop(self.driver, source, target)

    @allure.step('Ввод значения в поле')
    def send_keys_field(self, locator, keys):
        return self.driver.find_element(*locator).send_keys(keys)

    @allure.step('Получить текст элемента')
    def get_text_element(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step('Ожидает выполнение указанного условия')
    def wait_until_condition(self, condition, timeout=30):
        WebDriverWait(self.driver, timeout).until(condition)

    @allure.step('Ожидает изменение текста элемента от указанного начального значения')
    def find_and_wait_until_text_changes(self, locator, initial_text, timeout=30):
        self.wait_until_condition(
            lambda _: self.get_text_element(locator) != initial_text, timeout)
        return self.wait_element(locator)

    @allure.step('Безопасный клик с обработкой перекрытия')
    def safe_click(self, locator, timeout=30):
        element = WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step('Формирование локатора с динамическим значением')
    def format_locator(self, locator, value):
        method, locator_str = locator
        return method, locator_str.format(value)

    @allure.step('Поиск элемента с динамическим локатором')
    def find_with_dynamic_locator(self, locator, dynamic_value):
        formatted_locator = self.format_locator(locator, dynamic_value)
        return self.wait_element(formatted_locator)