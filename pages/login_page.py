import allure
from urls import Urls
from pages.base_page import BasePage
from locators.locators import Locators

class LoginPage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Навигация на страницу логина')
    def go_to_login_page(self):
        self.navigate_to_url(Urls.LOGIN_URL)

    @allure.step('Заполняем поле email')
    def enter_email(self, email):
        self.enter_text(Locators.EMAIL_INPUT, email)

    @allure.step('Заполняем поле pwd')
    def enter_pwd(self, pwd):
        self.enter_text(Locators.PWD_INPUT, pwd)

    @allure.step('Нажимаем кнопку логин')
    def click_login(self):
        self.click_on_element(Locators.ENTER_BUTTON)

    @allure.step('Выполняем логин Пользователя')
    def login(self, email, pwd):
        self.go_to_login_page()
        self.enter_email(email)
        self.enter_pwd(pwd)
        self.click_login()
