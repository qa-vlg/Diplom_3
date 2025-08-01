import allure
from locators.locators import Locators
from pages.base_page import BasePage

class MainPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Нажимаем кнопку Конструктора')
    def click_on_constructor_button(self):
        self.wait_for_element_to_disapear(Locators.MODAL_OVERLAY)
        self.click_on_element(Locators.CONSTRUCTOR_BUTTON)
    
    @allure.step('Нажимаем кнопку Лента Заказов')
    def click_on_orders_feed_button(self):
        self.wait_for_element_to_disapear(Locators.MODAL_OVERLAY)
        self.click_on_element(Locators.ORDERS_BUTTON)
    
    @allure.step('Нажимаем кнопку Личный Кабинет')
    def click_on_user_profile_button(self):
        self.wait_for_element_to_disapear(Locators.MODAL_OVERLAY)
        self.click_on_element(Locators.USER_ACCOUNT_BUTTON)

    @allure.step('Закрываем окно')
    def close_modal_click_on_x(self):
        self.click_on_element(Locators.INGREDIENT_MODAL_CLOSE_BUTTON)

    @allure.step('Нажимаем кнопку заказа')
    def click_on_order_button(self):
        self.click_on_element(Locators.ORDER_BUTTON)

    @allure.step('Переходим на Ленту Заказов')
    def go_to_orders_feed_page(self):
        self.click_on_orders_feed_button()
        return self.get_page_element_text(Locators.ORDER_PAGE_TITLE)
    
    @allure.step('Переходим на Конструктор')
    def go_to_constructor_page(self):
        self.click_on_constructor_button()
        return self.get_page_element_text(Locators.CONSTRUCTOR_PAGE_HEADER)
    
    @allure.step('Открываем и закрываем Щкно Ингредиента')
    def open_close_ingredient_info(self, ingredient):
        self.click_on_element(ingredient)
        self.close_modal_click_on_x()
        return self.element_not_present(Locators.INGREDIENT_MODAL_NAME)

    @allure.step('Проверяем компоненты Ингредиента')
    def check_ingredient_info(self, ingredient):
        self.click_on_element(ingredient)
        ingredients = self.get_all_elements(Locators.INGREDIENT_INFO)
        self.close_modal_click_on_x()
        return ingredients
    
    @allure.step('Добавляем Ингредиент в Заказ')
    def add_ingredient_to_order(self, counter, ingredient):
        initial_count = int(self.get_page_element_text(counter))
        self.drag_and_drops(ingredient, Locators.BUN_MAKER)
        updated_count = int(self.get_page_element_text(counter))
        return initial_count, updated_count
    
    @allure.step('Добавляем Ингредиенты в Заказ')
    def add_ingredients_to_order(self, bun, souse, filling):
        self.drag_and_drops(bun, Locators.BUN_MAKER)
        self.click_on_element(Locators.SOUSE_TAB)
        self.drag_and_drops(souse, Locators.BUN_MAKER)
        self.click_on_element(Locators.FILLING_TAB)
        self.drag_and_drops(filling, Locators.BUN_MAKER)
    
    @allure.step('Создаем Заказ')
    def create_order(self, bun, souse, filling):
        self.add_ingredients_to_order(bun, souse, filling)
        self.click_on_order_button()
        self.wait_for_element_to_be_present(Locators.PLACEHOLDER_ORDER_ID)
        self.wait_for_placeholder_refresh(Locators.ORDER_CONFIRM_MODAL_ID, '9999')
        order_id = self.get_page_element_text(Locators.ORDER_CONFIRM_MODAL_ID)
        self.dismiss_a_modal()
        return order_id
    