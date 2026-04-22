from pages.base_page import BasePage
from locators.locators import ForgotPasswordPageLocators
from locators.locators import ResetPasswordPageLocators
from selenium.webdriver.support import expected_conditions as EC

class ForgotPasswordPage(BasePage):

    def enter_email(self, email):
        self.send_keys(ForgotPasswordPageLocators.EMAIL_INPUT, email)

    def click_restore_button(self):
        self.click(ForgotPasswordPageLocators.RESTORE_BTN)
        self.wait.until(EC.url_contains("/reset-password"))