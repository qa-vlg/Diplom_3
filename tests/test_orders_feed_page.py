import pytest
import allure
from data import Ingredients


class TestOrdersFeedPage:

    @allure.title('Проверка информации Заказа')
    @allure.description('Проверяем информации Заказа при нажатию на него')
    def test_order_details_true(self, orders_feed_page):
        expected_result = orders_feed_page.view_order_details()
        assert expected_result == True

    @allure.title('Проверка добавление Заказа Пользователя в Ленту Заказов')
    @allure.description('Проверяем заказа Пользователя успешно добавлен в Ленту Заказов')
    def test_user_orders_added_to_orders_feed_true(self, user_profile_page_with_order, orders_feed_page):
        user_profile_page_with_order.go_to_user_profile()
        user_order_id = user_profile_page_with_order.go_to_user_order_history_tab()
        orders_feed_page.click_on_orders_feed_button()
        assert orders_feed_page.check_if_order_added_to_orders_feed(user_order_id) == True

    @allure.title('Проверка отображения Счетчика Заказов за все время')
    @allure.description('Проверяем корректное отображение Счетчика Заказов за все время после создания Заказа')
    @pytest.mark.parametrize("bun, souse, filling", [(Ingredients.bun_options[0], Ingredients.souse_options[0], Ingredients.filling_options[0])])
    def test_create_order_total_orders_increase_true(self, bun, souse, filling, orders_feed_page_total_count, orders_feed_page, main_page_with_login):
        initial_count = orders_feed_page_total_count
        main_page_with_login.go_to_constructor_page()
        main_page_with_login.create_order(bun, souse, filling)
        main_page_with_login.go_to_orders_feed_page()
        final_count = orders_feed_page.get_total_orders_count()
        assert initial_count < final_count

    @allure.title('Проверка отображения Счетчика Заказов за сегодня')
    @allure.description('Проверяем корректное отображение Счетчика Заказов за сегодня после создания Заказа')
    @pytest.mark.parametrize("bun, souse, filling", [(Ingredients.bun_options[1], Ingredients.souse_options[1], Ingredients.filling_options[1])])
    def test_create_order_todays_orders_increase_true(self, bun, souse, filling, orders_feed_page_todays_count, orders_feed_page, main_page_with_login):
        initial_count = orders_feed_page_todays_count
        main_page_with_login.go_to_constructor_page()
        main_page_with_login.create_order(bun, souse, filling)
        main_page_with_login.go_to_orders_feed_page()
        final_count = orders_feed_page.get_todays_orders_count()
        assert initial_count < final_count

    @allure.title('Проверка добавления Заказа Пользователя в Заказы в Работе')
    @allure.description('Проверяем корректное добавления Заказа Пользователя в Заказы в Работе')
    def test_order_added_to_in_progress_true(self, orders_feed_page, order):
        order_id = order
        orders_feed_page.click_on_orders_feed_button()
        expected_result = orders_feed_page.check_if_order_is_in_progress(order_id)
        assert expected_result == True
        