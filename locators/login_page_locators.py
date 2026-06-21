from selenium.webdriver.common.by import By

class LoginPageLocators:

    RECOVERY_PASSWORD_BUTTON = By.XPATH, '//*[text()="Восстановить пароль"]'
    EMAIL_INPUT = By.XPATH, '//input[@name="name"]'
    PASSWORD_INPUT = By.XPATH, '//input[@name="Пароль"]'
    ENTER_BUTTON = By.XPATH, '//button[text()="Войти"]'
    MODAL_WINDOW = By.XPATH, '//div[contains(@class, "Modal_modal_overlay__x2ZCr")]'
