from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from data.data import URL

class MainPage(BasePage):
    def click_button_feed_order(self):
        self.safe_click(MainPageLocators.feed_order_button)

    def click_button_constructor(self):
        self.safe_click(MainPageLocators.constructor_button)

    def click_button_arrange_order(self):
        self.click_element(MainPageLocators.arrange_order_button)

    def is_button_login_visible(self):
        return self.wait_element(MainPageLocators.login_button)

    def is_button_arrange_order_visible(self):
        return self.wait_element(MainPageLocators.arrange_order_button)

    def is_current_url_main(self):
        return self.check_current_url(URL.stellar_burgers)

    def click_ingredient_bun(self):
        self.click_element(MainPageLocators.r2d3_bun_ingredient)

    def is_ingredient_details_window_visible(self):
        return self.wait_element(MainPageLocators.details_ingredient_window)

    def is_ingredient_details_window_closed(self):
       return self.wait_element_close(MainPageLocators.details_ingredient_window)

    def close_ingredient_details_window(self):
        self.click_element(MainPageLocators.icon_exit_details_ingredient_window)

    def drag_ingredient_to_constructor(self):
        ingredient = self.wait_element(MainPageLocators.r2d3_bun_ingredient)
        counter = self.wait_element(MainPageLocators.counter_ingredient)
        self.drag_and_drop_element(ingredient, counter)

    def get_ingredient_counter_value(self):
        count_element = self.driver.find_element(*MainPageLocators.count_ingredient)
        return int(count_element.text)

    def get_order_id(self):
        self.find_and_wait_until_text_changes(MainPageLocators.order_id, "9999")
        return self.get_text_element(MainPageLocators.order_id)

    def click_exit_details_order_window(self):
        self.safe_click(MainPageLocators.icon_exit_details_order_window)
        self.wait_element_close(MainPageLocators.details_order_window)