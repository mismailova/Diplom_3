from selenium.webdriver.common.by import By

class ForgotPasswordPageLocators:
    EMAIL_INPUT = By.XPATH, '//input[@name="name"]'
    RECOVERY_BUTTON = By.XPATH, '//button[contains(., "Восстановить")]'
    MODAL_WINDOW = By.XPATH, '//div[contains(@class, "Modal_modal")]'