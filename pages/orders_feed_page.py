import allure
from pages.base_page import BasePage
from locators.locators import Locators


class OrdersFeedPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Нажимаем на Ленту Заказов')
    def click_on_orders_feed_button(self):
        self.click_on_element(Locators.ORDERS_BUTTON)

    @allure.step('Нажимаем на Заказ')
    def click_on_order_item(self, element):
        self.simple_click_on_element(element)

    @allure.step('Получаем список Заказов')
    def get_list_of_orders(self):
        orders = self.get_all_elements(Locators.LIST_OF_ORDERS)
        return orders

    @allure.step('Получаем список номеров Заказов')
    def get_list_of_orders_ids(self):
        orders = self.get_all_elements(Locators.LIST_OF_ORDERS_IDS)
        return orders
    
    @allure.step('Получаем список Заказов в работе')
    def get_list_of_orders_in_progress(self):
        self.wait_for_element_to_be_present(Locators.ALL_ORDERS_COMPLETED)
        self.wait_for_placeholder_refresh(Locators.ALL_ORDERS_COMPLETED, 'Все текущие заказы готовы!')
        orders_in_progress = self.get_all_elements(Locators.ORDER_ID_IN_PROGRESS)
        return orders_in_progress

    @allure.step('Получаем список номеров Заказов в работе')
    def get_list_of_order_ids(self, orders):
        order_ids = []
        for order in orders:
            order_ids.append(order.text)
        return order_ids
    
    @allure.step('Проверяем если Заказ добавлен в Ленту Заказов')
    def check_if_order_added_to_orders_feed(self, order_id):
        orders_in_feed = self.get_list_of_orders_ids()
        current_order_ids = self.get_list_of_order_ids(orders_in_feed)
        return order_id in current_order_ids
    
    @allure.step('Проверяем если Заказ в работе')
    def check_if_order_is_in_progress(self, order_id):
        current_orders_in_progress =  self.get_list_of_orders_in_progress()
        current_order_ids_in_progress = self.get_list_of_order_ids(current_orders_in_progress)
        order_id_formated = f'0{order_id}'
        return order_id_formated in current_order_ids_in_progress

    @allure.step('Получаем общее колличество Заказов')
    def get_total_orders_count(self):
        count = self.find_element_with_wait(Locators.TOTAL_ORDERS_COUNT).text
        return int(count)

    @allure.step('Получаем колличество Заказов за сегодня')
    def get_todays_orders_count(self):
        count = self.find_element_with_wait(Locators.TODAYS_ORDERS_COUNT).text
        return int(count)

    @allure.step('Смотрим детали Заказа')
    def view_order_details(self):
        orders = self.get_list_of_orders()
        self.click_on_a_list_item(orders[0])
        return self.element_is_present(Locators.ORDERS_FEED_ORDER_INFO_MODAL)
