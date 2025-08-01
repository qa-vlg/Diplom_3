import pytest
import allure
from data import PageText, Ingredients, IngredientCounter


class TestMainPage:

    @allure.title('Проверка перехода на страницу Конструктора')
    @allure.description('Переходим на страницу Конструктора по нажатию на кнопку')
    def test_user_redirects_to_constructor_page_true(self, main_page):
        main_page.go_to_orders_feed_page()
        expected_result = main_page.go_to_constructor_page()
        assert expected_result == PageText.main_page_header

    @allure.title('Проверка перехода на страницу Лента Заказов')
    @allure.description('Переходим на страницу Лента Заказов по нажатию на кнопку')
    def test_user_redirects_to_orders_feed_page_true(self, main_page):
        expected_result = main_page.go_to_orders_feed_page()
        assert expected_result == PageText.orders_feed_page_header

    @allure.title('Проверка инвормации Ингредиента')
    @allure.description('Проверяем информацию Ингредиента при нажатии на него')
    @pytest.mark.parametrize("ingredient", [Ingredients.bun_options[0]])
    def test_view_ingredient_info_true(self, main_page, ingredient):
        ingredient_info = main_page.check_ingredient_info(ingredient)
        assert len(ingredient_info) == Ingredients.number_of_ingredient_components

    @allure.title('Проверка закрытия окна Ингредиента')
    @allure.description('Проверяем закрытие окна Ингредиента по нажатию на х')
    @pytest.mark.parametrize("ingredient", [Ingredients.bun_options[1]])
    def test_click_on_x_closes_modal_true(self, main_page, ingredient):
        expected_result = main_page.open_close_ingredient_info(ingredient)
        assert expected_result == True
    
    @allure.title('Проверка отображение счетчика Ингредиентв')
    @allure.description('Проверяем корректное отображение счетчика Ингредиентв при добавлении его в Заказ')
    @pytest.mark.parametrize("counter, ingredient", [(IngredientCounter.bun_options_counter[0], Ingredients.bun_options[0])])
    def test_add_ingredient_counter_increase(self, counter, ingredient, main_page):
        initial_count, updated_count = main_page.add_ingredient_to_order(counter, ingredient)
        assert updated_count > initial_count

    @allure.title('Проверка создания Заказа')
    @allure.description('Проверяем корректное создания Заказа')
    @pytest.mark.parametrize("bun, souse, filling", [(Ingredients.bun_options[0], Ingredients.souse_options[0], Ingredients.filling_options[0]),
                                                     (Ingredients.bun_options[1], Ingredients.souse_options[1], Ingredients.filling_options[1])])
    def test_create_order_logged_in_user_true(self, bun, souse, filling, main_page_with_login):
        order_id = main_page_with_login.create_order(bun, souse, filling)
        assert order_id is not None and order_id != PageText.default_order_id
        