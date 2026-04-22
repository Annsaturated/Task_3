import allure
from pages.main_page import MainPage
from locators.locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC

@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на Конструктор")
    def test_click_constructor(self, driver):
        main = MainPage(driver)
        main.open()
        main.click_order_feed()
        main.click_constructor()
        assert main.is_visible(MainPageLocators.ORDER_FEED_BTN)

    @allure.title("Переход по клику на Ленту заказов")
    def test_click_order_feed(self, driver):
        main = MainPage(driver)
        main.open()
        main.click_order_feed()
        assert "feed" in driver.current_url

    @allure.title("Клик на ингредиент открывает попап с деталями")
    def test_ingredient_popup_appears(self, driver):
        main = MainPage(driver)
        main.open()
        main.click_ingredient()
        assert main.is_ingredient_popup_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_popup(self, driver):
        main = MainPage(driver)
        main.open()
        main.click_ingredient()
        main.close_popup()
        main.wait.until(lambda d: not main.is_ingredient_popup_displayed())
        assert not main.is_ingredient_popup_displayed()

    @allure.title("Добавление ингредиента в заказ увеличивает каунтер")
    def test_ingredient_counter_increases(self, driver, logged_in_user):
        main = MainPage(driver)
        main.open()
        old_count = main.get_bun_counter_value()
        main.add_ingredient_to_order(0)
        main.wait.until(lambda d: main.get_bun_counter_value() > old_count)
        assert main.get_bun_counter_value() > old_count

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_user_can_place_order(self, driver, logged_in_user):
        main = MainPage(driver)
        main.open()
        main.add_ingredient_to_order(0)
        main.wait.until(EC.element_to_be_clickable(MainPageLocators.PLACE_ORDER_BTN))
        main.place_order()
        order_number = main.get_order_number()
        assert order_number is not None and order_number != ""