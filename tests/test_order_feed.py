import allure
from pages.order_page import OrderPage
from pages.main_page import MainPage
from api.order_api import OrderAPI
from selenium.webdriver.support import expected_conditions as EC
from locators.locators import MainPageLocators

@allure.feature("Лента заказов")
class TestOrderFeed:

    @allure.title("Клик на заказ открывает попап с деталями")
    def test_order_popup(self, driver, logged_in_user_with_order):
        feed = OrderPage(driver)
        feed.open()
        feed.click_on_order()
        assert feed.is_order_details_displayed()

    @allure.title("Заказы пользователя из истории отображаются в ленте")
    def test_user_orders_appear_in_feed(self, driver, logged_in_user_with_order):
        feed = OrderPage(driver)
        feed.open()
        order_numbers_in_feed = feed.get_all_order_numbers()
        user_order_number = logged_in_user_with_order["order_number"]
        assert user_order_number in order_numbers_in_feed

    @allure.title("Счётчик Выполнено за всё время увеличивается")
    def test_completed_all_time_counter(self, driver, logged_in_user):
        feed = OrderPage(driver)
        feed.open()
        old_value = feed.get_completed_all_time()
        # создаём новый заказ через API
        new_order = OrderAPI.create_order_via_api(logged_in_user["token"])
        feed.refresh()
        feed.wait.until(lambda d: feed.get_completed_all_time() > old_value)
        assert feed.get_completed_all_time() > old_value

    @allure.title("Счётчик Выполнено за сегодня увеличивается")
    def test_completed_today_counter(self, driver, logged_in_user):
        feed = OrderPage(driver)
        feed.open()
        old_value = feed.get_completed_today()
        # создаём новый заказ через API
        OrderAPI.create_order_via_api(logged_in_user["token"])
        feed.refresh()
        feed.wait.until(lambda d: feed.get_completed_today() > old_value)
        assert feed.get_completed_today() > old_value

    @allure.title("Номер заказа появляется в разделе В работе")
    def test_order_appears_in_work(self, driver, logged_in_user):
        main = MainPage(driver)
        main.open()
        main.add_ingredient_to_order(0) # добавляем булку
        main.add_ingredient_to_order(2) # добавляем начинку
        main.wait.until(EC.element_to_be_clickable(MainPageLocators.PLACE_ORDER_BTN))
        main.place_order()
        # получаем номер заказа из модального окна
        order_number = main.get_order_number()
        # переходим на страницу ленты заказов
        feed = OrderPage(driver)
        feed.open()
        # проверяем, что номер заказа появился в разделе "В работе"
        assert order_number in feed.get_order_in_work_text()