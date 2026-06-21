import allure
from pages.base_page import BasePage
from locators.feed_page_locators import FeedPageLocators
import urls


class FeedPage(BasePage):

    @allure.step('Проверить отображение кнопки списка готовых заказов')
    def is_ready_orders_displayed(self):
        return self.find_element_with_wait(FeedPageLocators.READY_LIST).is_displayed()

    @allure.step('Нажать на заказ в списке заказов')
    def click_order_in_feed(self):
        self.go_to_url(urls.FEED_URL)
        self.click_element(FeedPageLocators.LAST_ORDER)

    @allure.step('Проверить открытие модального окна после клика по заказу в ленте')
    def check_window_opened(self):
        self.find_element_with_wait(FeedPageLocators.ORDER_MODAL_WINDOW)
        return self.find_element_with_wait(FeedPageLocators.STATUS_IN_MODAL_WINDOW)

    @allure.step('Проверить наличие номера заказа в "Ленте заказов"')
    def is_order_number_present(self, order_number):
        locator = FeedPageLocators.order_number_by_value(order_number)
        elements = self.find_elements_with_wait(locator)
        return len(elements) > 0

    @allure.step('Получить количество заказов')
    def get_counter_value(self, locator):
        return int(self.find_element_with_wait(locator).text)

    @allure.step('Проверить наличие номера заказа "В работе"')
    def is_order_number_in_progress(self, order_number):
        locator = FeedPageLocators.order_number_in_progress(order_number)
        elements = self.find_elements_with_wait(locator)
        return len(elements) > 0
