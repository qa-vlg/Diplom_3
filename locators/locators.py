from selenium.webdriver.common.by import By

class Locators:

    # header
    USER_ACCOUNT_BUTTON = (By.XPATH, ".//*[contains(@class, 'AppHeader_header') and text()='Личный Кабинет']")
    HOME_LOGO = (By.XPATH, ".//div[@class = 'AppHeader_header__logo__2D0X2']")
    ORDERS_BUTTON = (By.XPATH, ".//*[contains(@class, 'AppHeader_header') and text()='Лента Заказов']")
    CONSTRUCTOR_BUTTON = (By.XPATH, ".//*[contains(@class, 'AppHeader_header') and text()='Конструктор']")

    # user login page
    LOGIN_FORM = (By.XPATH, ".//form[contains(@class, 'Auth_form')]")
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PWD_INPUT = (By.XPATH, "//input[@type='password']")
    ENTER_BUTTON = (By.XPATH, ".//button[contains(@class, 'button_button') and text()='Войти']")
    FORGOT_PWD_LINK = (By.XPATH, ".//*[contains(@class, 'Auth_link') and text()='Восстановить пароль']")
    SHOW_PWD_BUTTON = (By.XPATH, ".//div[contains(@class, 'input__icon')]/*")
    PWD_FIELD_HIGHLIGHTED = (By.XPATH, ".//*[contains(@class, 'input_status_active')]")
    
    # user sign up page
    REGISTRATION_FORM = (By.XPATH, ".//form[contains(@class, 'Auth_form')]")
    NAME_INPUT = (By.XPATH, ".//label[text()='Имя']/following::input[1]")

    # pwd recovery page
    RECOVER_PWD_TITLE = (By.XPATH, ".//div[contains(@class, 'Auth_login')]/h2")
    RECOVER_BUTTON = (By.XPATH, ".//button[contains(@class, 'button_button') and text()='Восстановить']")
    SAVE_BUTTON = (By.XPATH, ".//button[contains(@class, 'button_button') and text() = 'Сохранить']")

    # user profile page
    PROFILE_PAGE_HEADER = (By.XPATH, ".//*[contains(@class, 'Account_link') and text() = 'Профиль']")
    PROFILE_OPTIONS = (By.XPATH, ".//*[contains(@class, 'Account_list')]")
    ORDER_HISTORY_TAB = (By.XPATH, ".//*[contains(@class, 'Account_link') and text()='История заказов']")
    EXIT_BUTTON = (By.XPATH, ".//button[contains(@class, 'Account_button') and text()='Выход']")

    # user orders
    USER_ORDER_ITEMS = (By.XPATH, ".//div[contains(@class, 'OrderHistory_textBox')]") #list of order IDs
    USER_ORDER_ITEM_ID = (By.XPATH, ".//div[contains(@class, 'OrderHistory_textBox')]/p[1]")

    # order page
    ORDER_PAGE_TITLE = (By.XPATH, ".//h1[text()='Лента заказов']")
    TOTAL_ORDERS_COUNT = (By.XPATH, ".//div[contains(@class, 'OrderFeed_ordersData')]/div[2]/*[contains(@class, 'OrderFeed_number')]")
    TODAYS_ORDERS_COUNT = (By.XPATH, ".//div[contains(@class, 'OrderFeed_ordersData')]/div[3]/*[contains(@class, 'OrderFeed_number')]")
    ORDERS_IN_PROGRESS_SECTION = (By.XPATH, ".//ul[contains(@class, 'OrderFeed_orderListReady')]")
    ORDER_ID_IN_PROGRESS = (By.XPATH, ".//*[contains(@class, 'OrderFeed_orderListReady')]/li")
    LIST_OF_ORDERS = (By.XPATH, ".//*[contains(@class, 'OrderFeed_list')]/li")
    LIST_OF_ORDERS_TOP_ELEMENT = (By.XPATH, ".//div[contains(@class, 'OrderFeed_contentBox')]/ul/li[1]")
    ORDERS_FEED_ORDER_INFO_MODAL = (By.XPATH, ".//div[contains(@class, 'Modal_orderBox')]")
    LIST_OF_ORDERS_IDS = (By.XPATH, ".//div[contains(@class, 'OrderHistory_textBox')]/p[1]")
    ALL_ORDERS_COMPLETED = (By.XPATH, ".//*[contains(@class, 'text text_type_main-small') and text()='Все текущие заказы готовы!']")

    # constructor page

    INGREDIENT_INFO = (By.XPATH, ".//*[contains(@class, 'Modal_modal__statsListItem')]") #list of items
    CONSTRUCTOR_PAGE_HEADER = (By.XPATH, ".//*[contains(@class, 'text') and text()='Соберите бургер']")
    SOUSE_TAB = (By.XPATH, ".//main[contains(@class, 'App_componentContainer')]//div[contains(@class, 'tab_tab')][2]")
    FILLING_TAB = (By.XPATH, ".//main[contains(@class, 'App_componentContainer')]//div[contains(@class, 'tab_tab')][3]")

    BUN_OPTION_1 = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Флюоресцентная булка')]")
    BUN_OPTION_1_COUNTER = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Флюоресцентная булка')]/preceding-sibling::*/p")

    BUN_OPTION_2 = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Краторная булка')]")
    BUN_OPTION_2_COUNTER = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Краторная булка')]/preceding-sibling::*/p")

    SOUSE_OPTION_1 = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Spicy-X')]")
    SOUSE_OPTION_1_COUNTER = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Spicy-X')]/preceding-sibling::*/p")

    SOUSE_OPTION_2 = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Space Sauce')]")
    SOUSE_OPTION_2_COUNTER = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Space Sauce')]/preceding-sibling::*/p")

    FILLING_OPTION_1 = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Биокотлета')]")
    FILLING_OPTION_1_COUNTER = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Биокотлета')]/preceding-sibling::*/p")

    FILLING_OPTION_2 = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Говяжий метеорит')]")
    FILLING_OPTION_2_COUNTER = (By.XPATH, ".//img[contains(@class, 'BurgerIngredient_ingredient') and contains(@alt,'Говяжий метеорит')]/preceding-sibling::*/p")

    BUN_MAKER = (By.XPATH, ".//*[contains(@class, 'constructor-element constructor-element_pos_top')]")
    INGREDIENT_MODAL_NAME = (By.XPATH, ".//div[contains(@class, 'Modal_modal__contentBox__sCy8X pt-10 pb-15')]/p")
    INGREDIENT_MODAL_CLOSE_BUTTON = (By.XPATH, ".//button[@type='button' and contains(@class, 'Modal_modal__close')]")
    INGREDIENT_COUNTER = (By.XPATH, "")
    ORDER_BUTTON = (By.XPATH, ".//button[contains(@class, 'button_button') and text() = 'Оформить заказ']")
    ORDER_CONFIRM_MODAL = (By.XPATH, ".//div[contains(@class, 'Modal_modal__contentBox')]")
    ORDER_CONFIRM_MODAL_ID = (By.XPATH, ".//div[contains(@class, 'Modal_modal__contentBox')]/h2")
    PLACEHOLDER_ORDER_ID = (By.XPATH, ".//*[contains(@class, 'Modal_modal__title_shadow') and text()='9999']")
    MODAL_OVERLAY = (By.XPATH, ".//*[contains(@class, 'Modal_modal__loading')]/following::div[@class='Modal_modal_overlay__x2ZCr']")
