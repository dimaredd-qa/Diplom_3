import allure


@allure.feature('Основной функционал')
@allure.story('Тесты функционала главной страницы')
class TestMainPage:

    @allure.title('Тест переход по клику на «Конструктор»')
    def test_click_constructor(self, main_page, feed_order_page):
        with allure.step('Открываем страницу Лента заказов'):
            feed_order_page.navigate_to_feed_order()
        with allure.step('Ожидаем список Лента заказов'):
            feed_order_page.wait_list_visible()
        with allure.step('Клик по кнопке Конструктор'):
            main_page.click_button_constructor()
        with allure.step('Проверяем отображение кнопки Войти в аккаунт и url главной страницы'):
            assert main_page.is_button_login_visible(), "Кнопка 'Войти в аккаунт' не отображается"
            assert main_page.is_current_url_main(), "Не удалось перейти на главную страницу"

    @allure.title('Тест переход по клику на раздел «Лента заказов»')
    def test_click_feed_order(self, main_page, feed_order_page):
        with allure.step('Клик по кнопке Лента заказов'):
            main_page.click_button_feed_order()
        with allure.step('Ожидаем список Лента заказов'):
            feed_order_page.wait_list_visible()
        with allure.step('Проверяем отображение заголовка Лента заказов и url страницы Ленты заказов'):
            assert feed_order_page.is_header_visible(), "Заголовок Лента заказов не отображается"
            assert feed_order_page.is_current_url_feed_order(), "Не удалось перейти на страницу Лента заказов"

    @allure.title('Тест появления окна с подробным описанием ингредиента')
    def test_open_window_details_ingredient(self, main_page):
        with allure.step('Клик на ингредиент "Флюоресцентная булка R2-D3"'):
            main_page.click_ingredient_bun()
        with allure.step('Проверяем отображение окна с подробным описанием ингредиента'):
            assert main_page.is_ingredient_details_window_visible()

    @allure.title('Тест закрытия окна с подробным описанием ингредиента')
    def test_exit_window_details_ingredient(self, main_page):
        with allure.step('Клик на ингредиент "Флюоресцентная булка R2-D3"'):
            main_page.click_ingredient_bun()
        with allure.step('Ожидаем отображение окна с подробным описанием ингредиента'):
            assert main_page.is_ingredient_details_window_visible()
        with allure.step('Клик на закрытие окна'):
            main_page.close_ingredient_details_window()
        with allure.step('Проверяем закрытое окна с подробным описанием ингредиента'):
            assert main_page.is_ingredient_details_window_closed()

    @allure.title('Тест перетаскивания ингредиента в конструктор')
    def test_drag_ingredient_to_constructor(self, main_page):
        with allure.step('Получаем начальное значение счётчика'):
            initial_count = main_page.get_ingredient_counter_value()
        with allure.step('Перетаскиваем ингредиент в конструктор'):
            main_page.drag_ingredient_to_constructor()
        with allure.step('Проверяем увеличение счётчика'):
            new_count = main_page.get_ingredient_counter_value()
            assert new_count > initial_count, f"Счётчик не увеличился. Было: {initial_count}, стало: {new_count}"