import allure
from locators.reset_password_page_locators import ResetPasswordPageLocators
from pages.base_page import BasePage


class ResetPasswordPage(BasePage):

    @allure.step('Нажать на иконку глаза')
    def click_eye_button(self):
        self.wait_until_close(ResetPasswordPageLocators.MODAL_WINDOW)
        self.click_element(ResetPasswordPageLocators.EYE_BUTTON)

    @allure.step('Проверить, что границы поля "Пароль" активны')
    def check_active_input(self):
        return self.find_element_with_wait(ResetPasswordPageLocators.ACTIVE_EMAIL_INPUT).is_displayed()
