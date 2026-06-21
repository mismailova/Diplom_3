import allure


class TestBurgerConstructor:

    @allure.title('Клик на карточку ингредиента')
    @allure.description('При клике на карточку ингредиента появляется модальное окно"')

    def test_click_ingredient_card(self, main_page):
        main_page.click_ingredient_card()

        assert main_page.check_ingredient_card_window()


    @allure.title('Закрытие модального окна по крестику')
    @allure.description('При клике на крестик модальное окно с деталями ингредиента закрывается')

    def test_close_ingredient_modal_window(self, main_page):
        main_page.click_ingredient_card()
        main_page.click_close_window_button()

        assert main_page.check_ingredient_card_window_closed()


    @allure.title('При добавлении ингредиента в заказ увеличивается каунтер')
    @allure.description('При добавлении ингредиента в заказ увеличивается каунтер')
    def test_counter_for_added_ingredient(self, main_page):
        main_page.move_ingredient_to_bun()

        assert main_page.get_ingredient_counter_value() == "2"