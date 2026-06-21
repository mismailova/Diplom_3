from selenium.webdriver.common.by import By

class MainPageLocators:

    ENTER_ACCOUNT_BUTTON = By.XPATH, '//a[@href="/account"]'
    MODAL_WINDOW = By.XPATH, '//div[contains(@class, "Modal_modal_overlay__x2ZCr")]'
    TEXT_BURGER = By.XPATH, '//*[text()="Соберите бургер"]'
    CONSTRUCTOR_BUTTON = By.XPATH, '//*[text()="Конструктор"]'
    FEED_BUTTON = By.XPATH, '//a[@href="/feed"]'
    INGREDIENT_CARD = By.XPATH, '//*[contains(@class, "BurgerIngredient") and text()="Краторная булка N-200i"]'
    CARD_INGREDIENT_WINDOW = By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]//p[contains(@class, 'text_type_main-medium')]"
    MODAL_CLOSE_BUTTON = By.XPATH, '//*[contains(@class, "Modal_modal__close")]'
    COUNTER = By.XPATH, '(//div[contains(@class, "counter_counter")])[1]'
    CONSTRUCTOR_ELEMENT = By.XPATH, '//div[contains(@class, "constructor-element")]'
    CREATE_ORDER_BUTTON = By.XPATH, "//button[text()='Оформить заказ']"
    ORDER_NUMBER = By.XPATH, '//*[contains(@class, "Modal_modal__title_shadow")]'
