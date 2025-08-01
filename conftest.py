import pytest
from urls import Urls
from data import Ingredients
from selenium import webdriver
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.user_profile import UserProfilePage
from helper import UserMethods, UserRandomData
from pages.orders_feed_page import OrdersFeedPage
from pages.password_reset_page import PwdResetPage


@pytest.fixture(params=['firefox', 'chrome'])
def driver(request):
    browser = request.param
    if browser == 'firefox':
        driver = webdriver.Firefox()
        driver.set_window_size(1440, 1100)
    else:
        driver = webdriver.Chrome()
        driver.set_window_size(1440, 1100)    
    yield driver
    driver.quit()

@pytest.fixture
def user():
    payload = UserRandomData.create_user_data()
    email = payload["email"]
    password = payload["password"]
    UserMethods.user_create(payload)
    response = UserMethods.user_login(payload)
    bearer_token = response[1]["accessToken"]
    yield email, password
    UserMethods.user_delete(bearer_token)

@pytest.fixture
def home_page(driver):
    driver.get(Urls.BASE_URL)
    return driver

@pytest.fixture
def login_page(driver, user):
    l_page = LoginPage(driver)
    l_page.go_to_login_page()
    email, password = user
    l_page.login(email, password)
    return l_page

@pytest.fixture
def main_page(driver, home_page):
    m_page = MainPage(driver)
    return m_page

@pytest.fixture
def main_page_with_login(driver, login_page):
    m_page = MainPage(driver)
    return m_page

@pytest.fixture
def orders_feed_page(driver, home_page):
    o_page = OrdersFeedPage(driver)
    o_page.click_on_orders_feed_button()
    return o_page

@pytest.fixture
def orders_feed_page_total_count(driver, home_page):
    o_page = OrdersFeedPage(driver)
    o_page.click_on_orders_feed_button()
    total_count = o_page.get_total_orders_count()
    return total_count

@pytest.fixture
def orders_feed_page_todays_count(driver, home_page):
    o_page = OrdersFeedPage(driver)
    o_page.click_on_orders_feed_button()
    todays_count = o_page.get_todays_orders_count()
    return todays_count

@pytest.fixture
def pwd_reset_page(driver, home_page):
    pr_page = PwdResetPage(driver)
    pr_page.click_on_user_profile_button()
    return pr_page

@pytest.fixture
def user_profile_page(driver, login_page):
    u_page = UserProfilePage(driver)
    #u_page.click_on_profile_button()
    return u_page

@pytest.fixture
def user_profile_page_with_order(driver, order):
    u_page = UserProfilePage(driver)
    u_page.click_on_profile_button()
    return u_page

@pytest.fixture
def order(driver, login_page):
    m_page = MainPage(driver)
    order_id = m_page.create_order(Ingredients.bun_options[1], Ingredients.souse_options[1], Ingredients.filling_options[1])
    return order_id
