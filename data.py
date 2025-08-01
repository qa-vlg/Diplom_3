from locators.locators import Locators

class Ingredients:
    number_of_ingredient_components = 4
    bun_options = [Locators.BUN_OPTION_1, Locators.BUN_OPTION_2]
    souse_options = [Locators.SOUSE_OPTION_1, Locators.SOUSE_OPTION_2]
    filling_options = [Locators.FILLING_OPTION_1, Locators.FILLING_OPTION_2]

class IngredientCounter:
    bun_options_counter = [Locators.BUN_OPTION_1_COUNTER, Locators.BUN_OPTION_2_COUNTER]
    souce_options_counter = [Locators.SOUSE_OPTION_1_COUNTER, Locators.SOUSE_OPTION_2_COUNTER]
    filling_options_counter = [Locators.FILLING_OPTION_1_COUNTER, Locators.FILLING_OPTION_2_COUNTER]

class PageText:

    main_page_header = 'Соберите бургер'
    orders_feed_page_header = 'Лента заказов'
    pwd_recoverypage_header = 'Восстановление пароля'
    profile_page_header = 'Профиль'
    default_order_id = '9999'
