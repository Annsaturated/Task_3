import allure
from pages.main_page import MainPage
from pages.account_page import AccountPage

@allure.feature("Личный кабинет")
class TestPersonalAccount:

    @allure.title("Переход по клику на Личный кабинет")
    def test_go_to_personal_account(self, driver, logged_in_user):
        main_page = MainPage(driver)
        main_page.wait_for_main_page()
        main_page.click_personal_account()
        assert "account" in driver.current_url

    @allure.title("Переход в раздел История заказов")
    def test_go_to_order_history(self, driver, logged_in_user):
        main_page = MainPage(driver)
        main_page.wait_for_main_page()
        main_page.click_personal_account()
        account_page = AccountPage(driver)
        account_page.go_to_order_history()
        assert "order-history" in driver.current_url

    @allure.title("Выход из аккаунта")
    def test_logout(self, driver, logged_in_user):
        main_page = MainPage(driver)
        main_page.wait_for_main_page()
        main_page.click_personal_account()
        account_page = AccountPage(driver)
        account_page.logout()
        assert account_page.is_logout_successful()