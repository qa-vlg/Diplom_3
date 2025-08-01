import allure
from data import PageText
from helper import UserRandomData

class TestPwdReset:

    @allure.title('Проверка восстановления Пароля')
    @allure.description('Проверяем восстановления Пароля')
    def test_pwd_reset_true(self, home_page, pwd_reset_page):
        email = UserRandomData.user_email()
        expected_result = pwd_reset_page.reset_pwd(email)
        assert expected_result == True

    @allure.title('Проверка перехода на страницу Восстановления Пароля')
    @allure.description('Проверяем переход на страницу восстановления Пароля')
    def test_redirect_to_pwd_recovery_page_true(self, pwd_reset_page):
        expected_result = pwd_reset_page.go_to_pwd_reset_page_and_verify_redirect()
        assert expected_result == PageText.pwd_recoverypage_header

    @allure.title('Проверка поля Пароля при нажатии кнопки показать/скрыть пароль')
    @allure.description('Проверяем подсветку поля Пароля при нажатии кнопки показать/скрыть пароль')
    def test_pwd_field_highlites_on_click_true(self, pwd_reset_page):
        email = UserRandomData.user_email()
        pwd_reset_page.reset_pwd(email)
        expected_result = pwd_reset_page.check_pwd_field_behaviour()
        assert expected_result == True
        