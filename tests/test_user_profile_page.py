import allure
from data import PageText


class TestUserProfilePage:

    @allure.title('Проверка перехода на страницу Пользователя')
    @allure.description('Проверяем переход на страницу Пользователя')
    def test_user_navigate_to_profile_page_true(self, user_profile_page):
        expected_result = user_profile_page.go_to_user_profile()
        assert expected_result == PageText.profile_page_header

    @allure.title('Проверка перехода на вкладку Истории Заказов Пользователя')
    @allure.description('Проверяем переход на вкладку Истории Заказов Пользователя')
    def test_user_navigates_to_orders_tab(self, order, user_profile_page):
        expected_order_id = f'#0{order}'
        user_profile_page.click_on_profile_button()
        actual_order_id = user_profile_page.go_to_user_order_history_tab()
        assert expected_order_id == actual_order_id

    @allure.title('Проверка выхода Пользователя из системы')
    @allure.description('Проверяем выход Пользователя из системы')
    def test_user_logs_out_true(self, user_profile_page):
        user_profile_page.go_to_user_profile()
        expected_result = user_profile_page.exit_user_account()
        assert expected_result == True
        