from selenium.webdriver.common.by import By

class MainPageLocators:
    feed_order_button = (By.XPATH, "//p[contains(text(),'Лента Заказов')]")
    constructor_button = (By.XPATH, "//p[contains(text(),'Конструктор')]")
    login_button = (By.XPATH, "//button[contains(text(),'Войти в аккаунт')]")
    arrange_order_button = (By.XPATH, "//button[contains(text(),'Оформить заказ')]")
    r2d3_bun_ingredient = (By.XPATH, "//p[contains(text(),'Флюоресцентная булка R2-D3')]")
    details_ingredient_window = (By.XPATH, "//h2[contains(text(),'Детали ингредиента')]")
    icon_exit_details_ingredient_window = (By.XPATH, "//button[contains(@class, 'Modal_modal__close_modified__3V5XS Modal_modal__close__TnseK')]")
    counter_ingredient = (By.XPATH, "//span[contains(@class, 'constructor-element__row')]")
    count_ingredient = (By.XPATH, "//p[contains(@class, 'text text_type_digits-medium mr-3')]")
    order_id = (By.XPATH, "//h2[contains(@class, 'Modal_modal__title_shadow__3ikwq Modal_modal__title__2L34m text text_type_digits-large mb-8')]")
    icon_exit_details_order_window = (By.XPATH, "//button[contains(@class, 'Modal_modal__close__TnseK')]")
    modal_overlay = (By.XPATH, "//div[contains(@class, 'Modal_modal_overlay__x2ZCr')]")
    details_order_window = (By.XPATH, "//div[contains(@class, 'Modal_modal__container__Wo2l_')]")

