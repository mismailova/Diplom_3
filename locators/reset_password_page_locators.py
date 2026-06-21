from selenium.webdriver.common.by import By

class ResetPasswordPageLocators:
    EYE_BUTTON = By.XPATH, '//div[contains(@class, "input__icon") and contains(@class, "input__icon-action")]'
    EMAIL_INPUT = By.XPATH, '//div[contains(@class, "input_status_active")]'
    MODAL_WINDOW = By.XPATH, '//div[contains(@class, "Modal_modal")]'
    ACTIVE_EMAIL_INPUT = By.XPATH, '//input[@type="text"]'
