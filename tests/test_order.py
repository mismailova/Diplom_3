import allure


class TestOrder:

    @allure.title('Создание заказа авторизованным пользователем')
    @allure.description('Создание заказа авторизованным пользователем')

    def test_create_order_by_authorised_user_success(self, login_page, main_page, create_user_with_api):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()
        main_page.is_text_burger_displayed()
        main_page.move_ingredient_to_bun()
        main_page.click_create_order_button()

        assert main_page.check_new_order_number()
