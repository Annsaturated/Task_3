import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from api.order_api import OrderAPI
from pages.login_page import LoginPage
from api.user_api import UserAPI
from pages.main_page import MainPage
from pages.account_page import AccountPage


BASE_URL = "https://stellarburgers.education-services.ru/"

def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome",
                     help="Browser: chrome or firefox")

@pytest.fixture(scope="function")
def driver(request):
    browser = request.config.getoption("--browser")
    if browser == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1920,1080")
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service, options=options)
    elif browser == "firefox":
        options = FirefoxOptions()
        options.add_argument("--width=1920")
        options.add_argument("--height=1080")
        service = Service(GeckoDriverManager().install())
        driver = webdriver.Firefox(service=service, options=options)
    else:
        raise ValueError(f"Unsupported browser: {browser}")
    
    driver.get(BASE_URL)
    yield driver
    driver.quit()

@pytest.fixture(scope="function")
def test_user():
    #Создаёт тестового пользователя через API, удаляет после теста
    user_data = UserAPI.create_random_user()
    yield user_data
    try:
        UserAPI.delete_user(user_data["token"])
    except Exception:
        pass

@pytest.fixture(scope="function")
def logged_in_user(driver, test_user):
    login_page = LoginPage(driver)
    login_page.open()
    login_page.login(test_user["email"], test_user["password"])
    # Ждём перехода на главную
    WebDriverWait(driver, 10).until(EC.url_to_be(BASE_URL))
    return test_user

@pytest.fixture(scope="function")
def logged_in_user_with_order(driver, test_user, logged_in_user):
    order_data = OrderAPI.create_order_via_api(test_user["token"])
    return {**test_user, "order_number": order_data["order_number"]}

@pytest.fixture
def main_page(driver):
    #Возвращает объект главной страницы (конструктор)
    return MainPage(driver)

@pytest.fixture
def account_page(driver):
    #Возвращает объект страницы личного кабинета
    return AccountPage(driver)