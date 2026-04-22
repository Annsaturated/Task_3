from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.locators import MainPageLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException

class MainPage(BasePage):
    def open(self):
        self.driver.get("https://stellarburgers.education-services.ru/")
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_BTN))
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.INGREDIENT))
        return self

    def click_constructor(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BTN)).click()

    def click_order_feed(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_FEED_BTN)).click()

    def click_ingredient(self, index=0):
        ingredients = self.wait.until(EC.visibility_of_all_elements_located(MainPageLocators.INGREDIENT))
        ingredients[index].click()

    def add_ingredient_to_order(self, index=0):
        ingredients = self.wait.until(EC.visibility_of_all_elements_located(MainPageLocators.INGREDIENT))
        ingredient = ingredients[index]
        constructor = self.wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_AREA))
        ActionChains(self.driver).drag_and_drop(ingredient, constructor).perform()
    
    def is_ingredient_popup_displayed(self):
        popup = MainPageLocators.MODAL_POPUP
        return self.is_visible(popup)

    def close_popup(self):
        close_btn = MainPageLocators.MODAL_CLOSE_BUTTON
        self.wait.until(EC.element_to_be_clickable(close_btn)).click()

    def get_bun_counter_value(self):
        #Возвращает текущее значение счётчика булки
        try:
            counter = self.wait.until(EC.visibility_of_element_located(MainPageLocators.BUN_COUNTER))
            return int(counter.text)
        except:
            return 0

    def place_order(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.PLACE_ORDER_BTN)).click()

    def get_order_number(self):
        # Извлекает номер заказа из модального окна
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(MainPageLocators.MODAL_POPUP))
        try:
            order_number_element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(MainPageLocators.ORDER_NUMBER_MODAL)
            )
            return int(order_number_element.text)
        except TimeoutException:
            # Если основной локатор не сработал, пробуем альтернативный
            order_number_element = WebDriverWait(self.driver, 5).until(
                EC.visibility_of_element_located(MainPageLocators.ORDER_NUMBER_MODAL_ALT)
            )
            return int(order_number_element.text)
    
    def click_personal_account(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_BTN)).click()
    
    def wait_for_main_page(self):
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_BTN))
        return self