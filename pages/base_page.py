from selenium.common import ElementClickInterceptedException
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.timeout = 15
        self.wait = WebDriverWait(self.driver, self.timeout)

    def go_to_url(self, url):
        self.driver.get(url)

    def find_element_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_element(*locator)

    def find_elements_with_wait(self, locator):
        self.wait.until(expected_conditions.visibility_of_element_located(locator))
        return self.driver.find_elements(*locator)

    def wait_until_close(self, locator):
        return self.wait.until(expected_conditions.invisibility_of_element_located(locator))

    def click_element(self, element):
        self.wait.until(expected_conditions.element_to_be_clickable(element))
        el = self.driver.find_element(*element)
        try:
            el.click()
        except ElementClickInterceptedException:
            self.driver.execute_script("arguments[0].click();", el)

    def get_text_from_element(self, locator):
        return self.find_element_with_wait(locator).text

    def fill_input(self, locator, text):
        self.find_element_with_wait(locator).send_keys(text)

    def wait_url(self, url):
        self.wait.until(expected_conditions.url_contains(url))

    def get_current_url(self):
        return self.driver.current_url

    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_element_with_wait(source_locator)
        target = self.find_element_with_wait(target_locator)

        js_script = """
            function fireEvent(element, type, dataTransfer) {
                const event = new DragEvent(type, {bubbles: true, cancelable: true, dataTransfer: dataTransfer});
                element.dispatchEvent(event);
            }
            const dataTransfer = new DataTransfer();
            fireEvent(arguments[0], 'dragstart', dataTransfer);
            fireEvent(arguments[1], 'dragenter', dataTransfer);
            fireEvent(arguments[1], 'dragover', dataTransfer);
            fireEvent(arguments[1], 'drop', dataTransfer);
            fireEvent(arguments[0], 'dragend', dataTransfer);
            """
        self.driver.execute_script(js_script, source, target)