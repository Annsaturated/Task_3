from pages.base_page import BasePage
from locators.locators import LoginPageLocators
import allure

class LoginPage(BasePage):
    @allure.step("Открытие страницы логина")
    def open(self):
        self.driver.get("https://stellarburgers.education-services.ru/login")
        return self
    
    @allure.step("Авторизация пользователя с email: {email}")
    def login(self, email, password):
        self.send_keys(LoginPageLocators.EMAIL_INPUT, email)
        self.send_keys(LoginPageLocators.PASSWORD_INPUT, password)
        self.click(LoginPageLocators.LOGIN_BTN)

    @allure.step("Клик по ссылке 'Восстановить пароль'")
    def click_forgot_password(self):
        self.click(LoginPageLocators.FORGOT_PASSWORD_LINK)
    
    @allure.step("Проверка отображения формы логина")
    def is_login_form_displayed(self):
        return self.is_visible(LoginPageLocators.LOGIN_BTN)