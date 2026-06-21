import allure
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage
import urls


class MainPage(BasePage):

    @allure.step('Кликнуть на кнопку "Личный кабинет" в неавторизованной зоне')
    def click_account_button_for_unauthorized(self):
        self.go_to_url(urls.MAIN_PAGE_URL)
        self.wait_until_close(MainPageLocators.MODAL_WINDOW)
        self.click_element(MainPageLocators.ENTER_ACCOUNT_BUTTON)

    @allure.step('Дождаться url логина')
    def wait_url_login(self):
        self.wait_url(urls.LOGIN_PAGE_URL)

    @allure.step('Дождаться url профиля')
    def wait_url_profile(self):
        self.wait_url(urls.PROFILE_URL)

    @allure.step('Кликнуть на кнопку "Личный кабинет" в авторизованной зоне')
    def click_account_button_for_authorized(self):
        self.wait_until_close(MainPageLocators.MODAL_WINDOW)
        self.find_element_with_wait(MainPageLocators.TEXT_BURGER).is_displayed()
        self.click_element(MainPageLocators.ENTER_ACCOUNT_BUTTON)

    @allure.step('Кликнуть на кнопку "Конструктор"')
    def click_constructor_button(self):
        self.find_element_with_wait(MainPageLocators.CONSTRUCTOR_BUTTON).is_displayed()
        self.click_element(MainPageLocators.CONSTRUCTOR_BUTTON)

    @allure.step('Проверить отображение текста "Соберите бургер"')
    def is_text_burger_displayed(self):
        self.wait_until_close(MainPageLocators.MODAL_WINDOW)
        return self.find_element_with_wait(MainPageLocators.TEXT_BURGER).is_displayed()

    @allure.step('Кликнуть на кнопку "Лента заказов"')
    def click_feed_button(self):
        self.wait_until_close(MainPageLocators.MODAL_WINDOW)
        self.find_element_with_wait(MainPageLocators.FEED_BUTTON).is_displayed()
        self.click_element(MainPageLocators.FEED_BUTTON)

    @allure.step('Кликнуть на ингредиент')
    def click_ingredient_card(self):
        self.go_to_url(urls.MAIN_PAGE_URL)
        self.click_element(MainPageLocators.INGREDIENT_CARD)
        self.find_element_with_wait(MainPageLocators.CARD_INGREDIENT_WINDOW).is_displayed()

    @allure.step('Проверить открытие модалки ингредиента')
    def check_ingredient_card_window(self):
        return self.find_element_with_wait(MainPageLocators.CARD_INGREDIENT_WINDOW).is_displayed()

    @allure.step('Кликнуть на иконку крестика')
    def click_close_window_button(self):
        self.click_element(MainPageLocators.MODAL_CLOSE_BUTTON)

    @allure.step('Проверить закрытие модалки ингредиента')
    def check_ingredient_card_window_closed(self):
        return self.wait_until_close(MainPageLocators.CARD_INGREDIENT_WINDOW)

    @allure.step('Перетащить ингредиент на булку')
    def move_ingredient_to_bun(self):
        self.go_to_url(urls.MAIN_PAGE_URL)
        self.drag_and_drop(MainPageLocators.INGREDIENT_CARD, MainPageLocators.CONSTRUCTOR_ELEMENT)

    @allure.step('Получить значение счётчика ингредиента')
    def get_ingredient_counter_value(self):
        return self.find_element_with_wait(MainPageLocators.COUNTER).text

    @allure.step('Нажать кнопку "Создать заказ"')
    def click_create_order_button(self):
        self.click_element(MainPageLocators.CREATE_ORDER_BUTTON)

    @allure.step('Проверить наличие номера заказа')
    def check_new_order_number(self):
        return self.find_element_with_wait(MainPageLocators.ORDER_NUMBER)

    @allure.step('Сохранить номер созданного заказа')
    def get_new_order_number(self):
        self.wait.until(
            lambda driver: self.find_element_with_wait(MainPageLocators.ORDER_NUMBER).text != "9999"
        )
        return self.find_element_with_wait(MainPageLocators.ORDER_NUMBER).text

    @allure.step('Отформатировать номер созданного заказа')
    def format_order_number(self, raw_number):
        return f"0{raw_number}"
