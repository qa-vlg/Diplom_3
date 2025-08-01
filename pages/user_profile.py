import allure
from pages.base_page import BasePage
from locators.locators import Locators

class UserProfilePage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Нажимаем на Личный Кабинет')
    def click_on_profile_button(self):
        self.wait_for_element_to_disapear(Locators.MODAL_OVERLAY)
        self.click_on_element(Locators.USER_ACCOUNT_BUTTON)

    @allure.step('Нажимаем на Историю Заказов')
    def click_on_order_history_tab(self):
        self.click_on_element(Locators.ORDER_HISTORY_TAB)

    @allure.step('Нажимаем на кнопку Выход')
    def click_on_exit_button(self):
        self.click_on_element(Locators.EXIT_BUTTON)

    @allure.step('Переходим на страницу Пользователя')
    def go_to_user_profile(self):
        self.click_on_profile_button()
        return self.get_page_element_text(Locators.PROFILE_PAGE_HEADER)
    
    @allure.step('Переходим на страницу Истории Заказов')
    def go_to_user_order_history_tab(self):
        self.click_on_order_history_tab()
        order_id = self.get_page_element_text(Locators.USER_ORDER_ITEM_ID)
        return order_id
    
    @allure.step('Выходим из аккаунта')
    def exit_user_account(self):
        self.click_on_exit_button()
        self.wait_for_element_to_disapear(Locators.MODAL_OVERLAY)
        return self.element_is_present(Locators.ENTER_BUTTON)
    