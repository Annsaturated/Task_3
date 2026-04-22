from pages.base_page import BasePage
from locators.locators import AccountPageLocators
from selenium.webdriver.support import expected_conditions as EC

class AccountPage(BasePage):
    def wait_for_page_load(self):
        self.wait.until(EC.visibility_of_element_located(AccountPageLocators.PROFILE_LINK))

    def go_to_order_history(self):
        self.wait_for_page_load()
        self.click(AccountPageLocators.ORDER_HISTORY_LINK)

    def logout(self):
        self.wait_for_page_load()
        self.click(AccountPageLocators.LOGOUT_BUTTON)
    
    def is_logout_successful(self):
        #Проверяет, что выход выполнен успешно (редирект на страницу логина)
        from pages.login_page import LoginPage
        login_page = LoginPage(self.driver)
        return login_page.is_login_form_displayed()