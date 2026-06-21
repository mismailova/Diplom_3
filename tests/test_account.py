import allure
import urls


class TestAccount:

    @allure.title('Переход по кнопке "Личный кабинет" для неавторизованного пользователя')
    @allure.description('При клике по кнопке "Личный кабинет" неавторизованный пользователь попадает на страницу авторизации')

    def test_account_button_for_unauthorized_user(self, login_page, main_page):
        main_page.click_account_button_for_unauthorized()
        main_page.wait_url_login()

        assert urls.LOGIN_PAGE_URL in main_page.get_current_url() and login_page.is_enter_button_displayed()


    @allure.title('Переход по кнопке "Личный кабинет"')
    @allure.description('Проверяется переход по кнопке "Личный кабинет" для авторизованного пользователя')

    def test_account_button_for_authorized_user(self, login_page, main_page, profile_page, create_user_with_api):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()
        main_page.click_account_button_for_authorized()
        main_page.wait_url_profile()

        assert (urls.PROFILE_URL in profile_page.get_current_url() and profile_page.is_order_history_button_displayed)


    @allure.title('Переход в раздел "История заказов"')
    @allure.description('При переходе в "Историю заказов" открывается страница истории')

    def test_click_on_order_history(self, login_page, main_page, profile_page, create_user_with_api):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()
        main_page.click_account_button_for_authorized()
        main_page.wait_url_profile()
        profile_page.click_order_history_button()

        assert urls.ORDER_HISTORY_URL in profile_page.get_current_url()


    @allure.title('Выход из личного кабинета')
    @allure.description('Переход по кнопке "Выход" ведет на страницу авторизации')

    def test_logout_user(self, login_page, main_page, profile_page, create_user_with_api):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()
        main_page.click_account_button_for_authorized()
        main_page.wait_url_profile()
        profile_page.click_exit_button()

        assert urls.LOGIN_PAGE_URL in profile_page.get_current_url() and login_page.is_enter_button_displayed()
