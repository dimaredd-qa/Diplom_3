from selenium.webdriver.common.by import By

class FeedOrderPageLocators:
    list_feed_order = (By.XPATH, "//ul[contains(@class, 'OrderFeed_list__OLh59')]")
    header_feed_order = (By.XPATH, "//h1[contains(text(),'Лента заказов')]")
    counter_completed_all_time = (By.XPATH, "//div[@class='undefined mb-15']//p[contains(@class, 'OrderFeed_number__2MbrQ') and normalize-space(text())]")
    counter_completed_today = (By.XPATH, "//p[contains(text(),'Выполнено за сегодня')]/following-sibling::p[contains(@class, 'OrderFeed_number__2MbrQ')]")
    constructor_button = (By.XPATH, "//p[contains(text(),'Конструктор')]")
    ORDER_IN_PROGRESS_LOCATOR = (By.XPATH, "//ul[contains(@class, 'OrderFeed_orderList')]/li[1]")