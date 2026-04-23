from pages.base_page import BasePage
from locators.locators import ResetPasswordPageLocators
from selenium.webdriver.support import expected_conditions as EC
import allure

class ResetPasswordPage(BasePage):
    @allure.step("Клик по иконке 'глаз' (показать/скрыть пароль)")
    def click_show_password_icon(self):
        self.click(ResetPasswordPageLocators.SHOW_PASSWORD_ICON)
    
    @allure.step("Проверка, что поле пароля подсвечено (активно)")
    def is_password_field_highlighted(self) -> bool:
        self.wait.until(
        EC.text_to_be_present_in_element_attribute(
            ResetPasswordPageLocators.FIELD_CONTAINER, "class", "input_status_active"
        )
    )
        return True
    
    @allure.step("Ввод нового пароля: {password}")
    def enter_new_password(self, password):
        self.send_keys(ResetPasswordPageLocators.PASSWORD_FIELD, password)