import allure
import urls
from locators.login_page_locators import LoginPageLocators
from pages.base_page import BasePage


class LoginPage(BasePage):

    @allure.step('Кликнуть на кнопку "Восстановить пароль"')
    def click_recovery_password_button(self):
        self.go_to_url(urls.LOGIN_PAGE_URL)
        self.click_element(LoginPageLocators.RECOVERY_PASSWORD_BUTTON)

    @allure.step('Ввести учетные данные для входа')
    def fill_login_form(self, user_data):
        self.go_to_url(urls.LOGIN_PAGE_URL)
        self.wait_until_close(LoginPageLocators.MODAL_WINDOW)
        self.fill_input(LoginPageLocators.EMAIL_INPUT, user_data['email'])
        self.fill_input(LoginPageLocators.PASSWORD_INPUT, user_data['password'])

    @allure.step('Нажать кнопку "Войти"')
    def click_login_button(self):
        self.wait_until_close(LoginPageLocators.MODAL_WINDOW)
        self.click_element(LoginPageLocators.ENTER_BUTTON)

    @allure.step('Проверить отображение кнопки "Войти"')
    def is_enter_button_displayed(self):
        self.wait_until_close(LoginPageLocators.MODAL_WINDOW)
        return self.find_element_with_wait(LoginPageLocators.ENTER_BUTTON).is_displayed()
