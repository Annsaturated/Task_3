from pages.base_page import BasePage
from locators.locators import ForgotPasswordPageLocators
from selenium.webdriver.support import expected_conditions as EC
import allure


class ForgotPasswordPage(BasePage):
    @allure.step("Ввод email для восстановления пароля: {email}")
    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    @allure.step("Нажатие кнопки 'Восстановить' и ожидание перехода на страницу сброса пароля")
    def click_restore_button(self):
        self.click(ForgotPasswordPageLocators.RESTORE_BTN)
        self.wait.until(EC.url_contains("/reset-password"))