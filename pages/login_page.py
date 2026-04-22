from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.locators import LoginPageLocators

class LoginPage(BasePage):

    def open(self):
        self.driver.get("https://stellarburgers.education-services.ru/login")
        return self

    def login(self, email, password):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BTN)

    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)

    def is_login_form_displayed(self):
        # Проверяем, что форма логина видна (например, кнопка "Войти")
        return self.is_visible(LoginPageLocators.LOGIN_BTN)