import allure
from pages.base_page import BasePage
from locators.locators import Locators

class PwdResetPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Нажимаем на Личный Кабине')
    def click_on_user_profile_button(self):
        self.click_on_element(Locators.USER_ACCOUNT_BUTTON)

    @allure.step('Переходим на страницу восстановления пароля')
    def go_to_pwd_reset_page(self):
        self.click_on_element(Locators.FORGOT_PWD_LINK)
    
    @allure.step('Нажимаем показать/скрыть пароль')
    def click_show_hide_pwd(self):
        self.simple_click_on_element(Locators.SHOW_PWD_BUTTON)
    
    @allure.step('Заполняем поле email')
    def enter_email(self, email):
        self.enter_text(Locators.EMAIL_INPUT, email)

    @allure.step('Нажимаем Восстановить пароль')
    def click_recover_pwd(self):
        self.click_on_element(Locators.RECOVER_BUTTON)

    @allure.step('Проверяем переход на страницу восстановления пароля')
    def go_to_pwd_reset_page_and_verify_redirect(self):
        self.go_to_pwd_reset_page()
        return self.get_page_element_text(Locators.RECOVER_PWD_TITLE)
    
    @allure.step('Восстанавливаем пароль')
    def reset_pwd(self, email):
        self.go_to_pwd_reset_page()
        self.enter_email(email)
        self.click_recover_pwd()
        return self.element_is_present(Locators.SAVE_BUTTON)
    
    @allure.step('Проверяем подсветку поля ввода пароля')
    def check_pwd_field_behaviour(self):
        self.click_show_hide_pwd()
        return self.element_is_present(Locators.PWD_FIELD_HIGHLIGHTED)
    