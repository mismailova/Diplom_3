import allure
import urls
import pytest
from locators.feed_page_locators import FeedPageLocators


class TestFeed:

    @allure.title('Просмотр заказа в ленте заказов')
    @allure.description('При клике по заказу открывается модальное окно с детялями заказа')

    def test_click_order_in_feed_page(self, login_page, feed_page, create_user_with_api):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()
        feed_page.click_order_in_feed()
        feed_page.check_window_opened()

        assert feed_page.check_window_opened()


    @allure.title('Заказы пользователя из раздела "История заказов" отображаются на странице "Лента заказов"')
    @allure.description('Заказы пользователя из раздела "История заказов" отображаются на странице "Лента заказов"')

    def test_order_in_history_matches_feed(self, login_page, main_page, feed_page, profile_page, create_user_with_api):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()

        main_page.is_text_burger_displayed()
        main_page.move_ingredient_to_bun()
        main_page.click_create_order_button()

        main_page.click_close_window_button()
        main_page.click_account_button_for_authorized()
        profile_page.click_order_history_button()
        order_number = profile_page.get_new_order_number()

        feed_page.go_to_url(urls.FEED_URL)

        assert feed_page.is_order_number_present(order_number)


    @pytest.mark.parametrize("counter_locator, counter_name", [
        (FeedPageLocators.TOTAL_ORDERS_COUNTER, "Выполнено за всё время"),
        (FeedPageLocators.TODAY_ORDERS_COUNTER, "Выполнено за сегодня"),
    ])
    @allure.title('После создания заказа счётчик "{counter_name}" увеличивается')
    @allure.description('После создания заказа счётчик "{counter_name}" увеличивается')

    def test_counter_increases(self, login_page, main_page, feed_page, create_user_with_api, counter_locator, counter_name):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()
        main_page.click_account_button_for_authorized() # шаг не несет смысловой нагрузки, но помогает обойти причуды firefox
        main_page.click_feed_button()

        counter_before = feed_page.get_counter_value(counter_locator)

        main_page.click_constructor_button()
        main_page.is_text_burger_displayed()
        main_page.move_ingredient_to_bun()
        main_page.click_create_order_button()
        main_page.click_close_window_button()

        main_page.click_feed_button()
        counter_after = feed_page.get_counter_value(counter_locator)

        assert counter_after > counter_before, f'Счётчик "{counter_name}": было {counter_before}, стало {counter_after}'


    @allure.title('После оформления заказа его номер появляется в разделе "В работе"')
    @allure.description('После оформления заказа его номер появляется в разделе "В работе"')

    def test_counter_increases(self, login_page, main_page, feed_page, create_user_with_api):
        login_page.fill_login_form(create_user_with_api)
        login_page.click_login_button()

        main_page.is_text_burger_displayed()
        main_page.move_ingredient_to_bun()
        main_page.click_create_order_button()

        raw_number = main_page.get_new_order_number()
        order_number = main_page.format_order_number(raw_number)
        main_page.click_close_window_button()
        main_page.click_feed_button()

        assert feed_page.is_order_number_in_progress(order_number)
