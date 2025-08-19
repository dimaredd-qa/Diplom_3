import allure

@allure.feature('Раздел «Лента заказов»')
@allure.story('Тесты функционала Ленты заказов')
class TestFeedOrderPage:

    @allure.title('Тест увеличение счётчика заказов «Выполнено за всё время»')
    def test_increased_counter_completed_all_time(self, auth_main_page, feed_order_page):
        with allure.step('Получаем начальный счётчик заказов'):
            auth_main_page.is_button_arrange_order_visible()
            auth_main_page.click_button_feed_order()
            feed_order_page.is_header_visible()
            initial_total_orders = int(feed_order_page.get_total_all_time())
            feed_order_page.click_button_constructor()

        with allure.step('Создание нового заказа и получение его id заказа'):
            auth_main_page.is_button_arrange_order_visible()
            auth_main_page.drag_ingredient_to_constructor()
            auth_main_page.click_button_arrange_order()
            auth_main_page.get_order_id()
            auth_main_page.click_exit_details_order_window()

        with allure.step('Проверяем общий счётчик заказов увеличился'):
            auth_main_page.click_button_feed_order()
            feed_order_page.is_header_visible()
            new_total_orders = int(feed_order_page.get_total_all_time())
            assert initial_total_orders is not None, "Начальный счетчик не найден"
            assert new_total_orders is not None, "Новый счетчик не найден"
            assert new_total_orders > initial_total_orders, f"Счетчик не увеличился. Было: {initial_total_orders}, стало: {new_total_orders}"

    @allure.title('Тест увеличение счётчика заказов «Выполнено за сегодня»')
    def test_increased_counter_completed_for_today(self, auth_main_page, feed_order_page):
        with allure.step('Получаем начальный счётчик заказов за сегодня'):
            auth_main_page.is_button_arrange_order_visible()
            auth_main_page.click_button_feed_order()
            feed_order_page.is_header_visible()
            initial_total_orders = int(feed_order_page.get_total_today())
            feed_order_page.click_button_constructor()

        with allure.step('Создание нового заказа и получение его id заказа'):
            auth_main_page.is_button_arrange_order_visible()
            auth_main_page.drag_ingredient_to_constructor()
            auth_main_page.click_button_arrange_order()
            auth_main_page.get_order_id()
            auth_main_page.click_exit_details_order_window()

        with allure.step('Проверяем счётчик заказов за сегодня увеличился'):
            auth_main_page.click_button_feed_order()
            feed_order_page.is_header_visible()
            new_total_orders = int(feed_order_page.get_total_today())
            assert initial_total_orders is not None, "Начальный счетчик не найден"
            assert new_total_orders is not None, "Новый счетчик не найден"
            assert new_total_orders > initial_total_orders, f"Счетчик не увеличился. Было: {initial_total_orders}, стало: {new_total_orders}"

    @allure.title('Тест отображения номера заказа в разделе "В работе"')
    def test_order_number_appears_in_progress_after_order_placement(self, auth_main_page, feed_order_page):
        with allure.step('Создание нового заказа и получение его id заказа'):
            auth_main_page.is_button_arrange_order_visible()
            auth_main_page.drag_ingredient_to_constructor()
            auth_main_page.click_button_arrange_order()
            order_id = auth_main_page.get_order_id()
            auth_main_page.click_exit_details_order_window()

        with allure.step('Проверяем номер заказа появился в разделе "В работе"'):
            auth_main_page.click_button_feed_order()
            feed_order_page.is_header_visible()
            assert feed_order_page.is_order_number_in_progress(order_id), \
                f"Номер заказа {order_id} не появился в разделе 'В работе'"