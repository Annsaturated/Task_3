import allure
from pages.main_page import MainPage
from locators.locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC

@allure.feature("Основной функционал")
class TestMainFunctionality:

    @allure.title("Переход по клику на Конструктор")
    def test_click_constructor(self, main_page: MainPage):
        main_page.open()
        main_page.click_order_feed()
        main_page.click_constructor()
        assert main_page.is_visible(MainPageLocators.ORDER_FEED_BTN)

    @allure.title("Переход по клику на Ленту заказов")
    def test_click_order_feed(self, main_page: MainPage):
        main_page.open()
        main_page.click_order_feed()
        assert main_page.is_on_order_feed_page()

    @allure.title("Клик на ингредиент открывает попап с деталями")
    def test_ingredient_popup_appears(self, main_page: MainPage):
        main_page.open()
        main_page.click_ingredient()
        assert main_page.is_ingredient_popup_displayed()

    @allure.title("Всплывающее окно закрывается кликом по крестику")
    def test_close_ingredient_popup(self, main_page: MainPage):
        main_page.open()
        main_page.click_ingredient()
        main_page.close_popup()
        main_page.wait.until(lambda d: not main_page.is_ingredient_popup_displayed())
        assert not main_page.is_ingredient_popup_displayed()

    @allure.title("Добавление ингредиента в заказ увеличивает каунтер")
    def test_ingredient_counter_increases(self, main_page: MainPage, logged_in_user):
        main_page.open()
        old_count = main_page.get_bun_counter_value()
        main_page.add_ingredient_to_order(0)
        main_page.wait.until(lambda d: main_page.get_bun_counter_value() > old_count)
        assert main_page.get_bun_counter_value() > old_count

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_logged_user_can_place_order(self, main_page: MainPage, logged_in_user):
        main_page.open()
        main_page.add_ingredient_to_order(0)
        main_page.wait.until(EC.element_to_be_clickable(MainPageLocators.PLACE_ORDER_BTN))
        main_page.place_order()
        order_number = main_page.get_order_number()
        assert order_number is not None and order_number != ""