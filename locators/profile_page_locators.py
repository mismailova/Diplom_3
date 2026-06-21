from selenium.webdriver.common.by import By

class ProfilePageLocators:

    ORDER_HISTORY_BUTTON = By.XPATH, '//*[contains(@class, "Account_link") and text()="История заказов"]'
    EXIT_BUTTON = By.XPATH, "//button[text()='Выход']"
    ORDER_NUMBER = (By.CSS_SELECTOR, "p.text_type_digits-default")

    @staticmethod
    def order_number_by_value(order_number):
        return (
            By.XPATH, f"//p[contains(@class, 'text_type_digits-default') and text()='{order_number}']"
        )
