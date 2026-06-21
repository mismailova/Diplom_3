import allure
import urls


class TestRecoveryPassword:

    @allure.title('Переход по кнопке "Восстановить пароль"')
    @allure.description('Проверяется переход по кнопке "Восстановить пароль" к странице восстановления пароля')

    def test_transition_from_recovery_password_button(self, login_page):
        login_page.click_recovery_password_button()

        assert urls.FORGOT_PASSWORD_URL in login_page.get_current_url()


    @allure.title('Ввод почты и клик по кнопке "Восстановить')
    @allure.description('Проверяется клик по кнопке "Восстановить" при введенной почте')

    def test_transition_from_recovery_button(self, forgot_password_page):
        forgot_password_page.fill_email_input()
        forgot_password_page.click_recovery_button()

        assert urls.RESET_PASSWORD_URL in forgot_password_page.get_current_url()


    @allure.title('Клик по кнопке показать')
    @allure.description('Клик по иконке глаза делает поле активным')

    def test_click_eye_button(self, forgot_password_page, reset_password_page):
        forgot_password_page.fill_email_input()
        forgot_password_page.click_recovery_button()
        reset_password_page.click_eye_button()

        assert reset_password_page.check_active_input()
