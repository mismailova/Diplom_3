import pytest
from selenium import webdriver
import data
from pages.feed_page import FeedPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.main_page import MainPage
from pages.profile_page import ProfilePage
from pages.reset_password_page import ResetPasswordPage
from api import user_api

# Фикстура для запуска в двух браузерах
@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == 'chrome':
        browser_name = webdriver.Chrome()
        data.DRIVER_NAME = 'chrome'
    else:
        browser_name = webdriver.Firefox()
        data.DRIVER_NAME = 'firefox'

    yield browser_name
    browser_name.quit()


# Фикстура для создания пользователя
@pytest.fixture(scope="session")
def create_user_with_api():
    user_data = user_api.create_user()
    yield user_data


# Фикстуры страниц

@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    return page

@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    return page

@pytest.fixture
def profile_page(driver):
    page = ProfilePage(driver)
    return page

@pytest.fixture
def forgot_password_page(driver):
    page = ForgotPasswordPage(driver)
    return page

@pytest.fixture
def reset_password_page(driver):
    page = ResetPasswordPage(driver)
    return page

@pytest.fixture
def feed_page(driver):
    page = FeedPage(driver)
    return page


