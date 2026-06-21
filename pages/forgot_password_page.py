import allure
import data
import urls
from locators.forgot_password_page_locators import ForgotPasswordPageLocators
from pages.base_page import BasePage


class ForgotPasswordPage(BasePage):

    @allure.step('Ввести email')
    def fill_email_input(self):
        self.go_to_url(urls.FORGOT_PASSWORD_URL)
        self.fill_input(ForgotPasswordPageLocators.EMAIL_INPUT, data.SAMPLE_EMAIL)

    @allure.step('Нажать кнопку "Восстановить"')
    def click_recovery_button(self):
        self.click_element(ForgotPasswordPageLocators.RECOVERY_BUTTON)
        self.wait_until_close(ForgotPasswordPageLocators.MODAL_WINDOW)
        self.wait_url(urls.RESET_PASSWORD_URL)
