import allure
import urls


class TestMainPage:

    @allure.title('Переход по кнопке "Конструктор"')
    @allure.description('При клике по кнопке "Конструктор" отображается конструктор"')

    def test_constructor_button(self, main_page):
        main_page.go_to_url(urls.LOGIN_PAGE_URL)
        main_page.click_constructor_button()

        assert main_page.is_text_burger_displayed()


    @allure.title('Переход по кнопке "Лента заказов"')
    @allure.description('При клике по кнопке "Лента заказов" отображается страница с заказами"')

    def test_feed_button(self, main_page, feed_page):
        main_page.go_to_url(urls.MAIN_PAGE_URL)
        main_page.click_feed_button()

        assert urls.FEED_URL in feed_page.get_current_url() and feed_page.is_ready_orders_displayed()
