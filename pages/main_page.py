from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.locators import MainPageLocators
import re
from selenium.webdriver.support.ui import WebDriverWait
import allure

class MainPage(BasePage):
    @allure.step("Открытие главной страницы")
    def open(self):
        self.driver.get("https://stellarburgers.education-services.ru/")
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_BTN))
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.INGREDIENT))
        return self
    
    @allure.step("Клик на кнопку 'Конструктор'")
    def click_constructor(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.CONSTRUCTOR_BTN)).click()
    
    @allure.step("Клик на кнопку 'Лента заказов'")
    def click_order_feed(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.ORDER_FEED_BTN)).click()

    @allure.step("Клик на ингредиент (индекс: {index})")
    def click_ingredient(self, index=0):
        ingredients = self.wait.until(EC.visibility_of_all_elements_located(MainPageLocators.INGREDIENT))
        ingredients[index].click()

    @allure.step("Добавление ингредиента (индекс: {index}) в заказ перетаскиванием")
    def add_ingredient_to_order(self, index=0):
        ingredients = self.wait.until(EC.visibility_of_all_elements_located(MainPageLocators.INGREDIENT))
        ingredient = ingredients[index]
        constructor = self.wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_AREA))
        ActionChains(self.driver).drag_and_drop(ingredient, constructor).perform()
    
    @allure.step("Проверка отображения всплывающего окна с деталями ингредиента")
    def is_ingredient_popup_displayed(self):
        popup = MainPageLocators.MODAL_POPUP
        return self.is_visible(popup)

    @allure.step("Закрытие всплывающего окна крестиком")
    def close_popup(self):
        close_btn = MainPageLocators.MODAL_CLOSE_BUTTON
        self.wait.until(EC.element_to_be_clickable(close_btn)).click()

    @allure.step("Получение значения счётчика булки")
    def get_bun_counter_value(self):
        try:
            counter = self.wait.until(EC.visibility_of_element_located(MainPageLocators.BUN_COUNTER))
            return int(counter.text)
        except:
            return 0
        
    @allure.step("Нажатие кнопки 'Оформить заказ'")
    def place_order(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.PLACE_ORDER_BTN)).click()
    
    @allure.step("Получение номера заказа из модального окна")
    def get_order_number(self):
    # Ждём видимости элемента с номером заказа
        element = WebDriverWait(self.driver, 20).until(
        EC.visibility_of_element_located(MainPageLocators.ORDER_NUMBER_MODAL)
    )
        text = element.text
    # Извлекаем все цифры из строки
        match = re.search(r'\d+', text)
        if match:
            return match.group()
        raise AssertionError(f"Не найден номер заказа в тексте: '{text}'")
    
    @allure.step("Клик на кнопку 'Личный кабинет'")
    def click_personal_account(self):
        self.wait.until(EC.element_to_be_clickable(MainPageLocators.PERSONAL_ACCOUNT_BTN)).click()
    
    @allure.step("Ожидание загрузки главной страницы (видимость кнопки 'Конструктор')")
    def wait_for_main_page(self):
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.CONSTRUCTOR_BTN))
        return self
    
    @allure.step("Проверка нахождения на странице ленты заказов (по URL)")
    def is_on_order_feed_page(self):
        return "/feed" in self.driver.current_url