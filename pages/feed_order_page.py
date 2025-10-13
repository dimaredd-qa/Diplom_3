from selenium.common import TimeoutException, NoSuchElementException


from pages.base_page import BasePage
from data.data import URL
from locators.feed_order_page_locators import FeedOrderPageLocators

class FeedOrderPage(BasePage):
    def navigate_to_feed_order(self):
        self.navigate_to(URL.stellar_burgers_feed)

    def wait_list_visible(self):
        self.wait_element(FeedOrderPageLocators.list_feed_order)

    def is_header_visible(self):
        button = self.wait_element(FeedOrderPageLocators.header_feed_order)
        return button.is_displayed()

    def is_current_url_feed_order(self):
        return self.check_current_url(URL.stellar_burgers_feed)

    def get_total_all_time(self):
        return self.get_text_element(FeedOrderPageLocators.counter_completed_all_time)

    def get_total_today(self):
        return self.get_text_element(FeedOrderPageLocators.counter_completed_today)

    def click_button_constructor(self):
        self.click_element(FeedOrderPageLocators.constructor_button)

    def is_order_number_in_progress(self, order_id):
        try:
            self.find_with_dynamic_locator(FeedOrderPageLocators.ORDER_IN_PROGRESS_LOCATOR, order_id)
            return True
        except (TimeoutException, NoSuchElementException):
            return False