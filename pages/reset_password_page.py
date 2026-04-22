from pages.base_page import BasePage
from locators.locators import ResetPasswordPageLocators
from selenium.webdriver.support import expected_conditions as EC

class ResetPasswordPage(BasePage):
    def click_show_password_icon(self):
        self.click(ResetPasswordPageLocators.SHOW_PASSWORD_ICON)

    def is_password_field_highlighted(self):
        container = self.wait.until(EC.visibility_of_element_located(ResetPasswordPageLocators.PASSWORD_INPUT_ACTIVE))
        return "input_status_active" in container.get_attribute("class")

    def enter_new_password(self, password):
        self.send_keys(ResetPasswordPageLocators.PASSWORD_FIELD, password)