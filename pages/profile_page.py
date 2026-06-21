import allure
import urls
from pages.base_page import BasePage
from locators.profile_page_locators import ProfilePageLocators


class ProfilePage(BasePage):

    @allure.step('Кликнуть на кнопку "История заказов"')
    def click_order_history_button(self):
        self.click_element(ProfilePageLocators.ORDER_HISTORY_BUTTON)
        self.wait_url(urls.ORDER_HISTORY_URL)

    @allure.step('Кликнуть на кнопку "Выход"')
    def click_exit_button(self):
        self.click_element(ProfilePageLocators.EXIT_BUTTON)
        self.wait_url(urls.LOGIN_PAGE_URL)

    @allure.step('Проверить отображение кнопки "История заказов"')
    def is_order_history_button_displayed(self):
        return self.find_element_with_wait(ProfilePageLocators.ORDER_HISTORY_BUTTON).is_displayed()

    @allure.step('Проверить наличие номера заказа в "Истории заказов"')
    def is_order_number_present(self, order_number):
        locator = ProfilePageLocators.order_number_by_value(order_number)
        elements = (self.find_elements_with_wait(locator))
        return len(elements) > 0

    @allure.step('Сохранить номер заказа')
    def get_new_order_number(self):
        return self.get_text_from_element(ProfilePageLocators.ORDER_NUMBER)
