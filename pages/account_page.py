from pages.base_page import BasePage
from locators.locators import AccountPageLocators
from selenium.webdriver.support import expected_conditions as EC
import allure

class AccountPage(BasePage):
    @allure.step("Ожидание загрузки профиля")
    def wait_for_page_load(self):
        self.wait.until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_LINK))

    @allure.step("Переход в раздел 'История заказов'")
    def go_to_order_history(self):
        self.wait_for_page_load()
        self.click(AccountPageLocators.ORDER_HISTORY_LINK)

    @allure.step("Выход из аккаунта")
    def logout(self):
        self.wait_for_page_load()
        self.click(AccountPageLocators.LOGOUT_BUTTON)

    @allure.step("Проверка успешного выхода из аккаунта")
    def is_logout_successful(self):
        from pages.login_page import LoginPage
        login_page = LoginPage(self.driver)
        return login_page.is_login_form_displayed()
    
    @allure.step("Проверка нахождения на странице личного кабинета (по URL)")
    def is_on_account_page(self):
        return "account" in self.driver.current_url
    
    @allure.step("Проверка нахождения на странице истории заказов (по URL)")
    def is_on_order_history_page(self):
        return "order-history" in self.driver.current_url