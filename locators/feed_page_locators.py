from selenium.webdriver.common.by import By

class FeedPageLocators:
    READY_LIST = By.XPATH, '//*[text()="Готовы:"]'
    LAST_ORDER = By.XPATH, '//*[contains (@class, "OrderHistory_listItem")][1]'
    ORDER_MODAL_WINDOW = By.XPATH, '//*[contains (@class, "Modal_orderBox")]'
    STATUS_IN_MODAL_WINDOW = By.XPATH, '//*[contains(@class, "undefined text") and text()="Выполнен"]'
    TOTAL_ORDERS_COUNTER = By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p"
    TODAY_ORDERS_COUNTER = By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p"

    @staticmethod
    def order_number_by_value(order_number):
        return (
            By.XPATH, f"//p[contains(@class, 'text_type_digits-default') and text()='{order_number}']"
        )

    @staticmethod
    def order_number_in_progress(order_number):
        return (
            By.XPATH,
            f"//p[text()='В работе:']/following-sibling::ul[contains(@class, 'OrderFeed_orderList__')][1]"
            f"//li[contains(@class, 'text_type_digits-default') and contains(., '{order_number}')]"
        )
