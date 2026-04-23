from selenium.webdriver.common.by import By
from pages.base_page import BasePage
from locators.locators import OrderPageLocators
from selenium.webdriver.support import expected_conditions as EC
import re
import allure

class OrderPage(BasePage):
    @allure.step("Открытие страницы ленты заказов")
    def open(self):
        self.driver.get("https://stellarburgers.education-services.ru/feed")
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.FEED_TITLE))
        return self
    
    @allure.step("Клик на заказ с индексом {index}")
    def click_on_order(self, index=0):
        orders = self.wait.until(EC.visibility_of_all_elements_located(OrderPageLocators.ORDER_CARD))
        self.driver.execute_script("arguments[0].scrollIntoView(true);", orders[index])
        self.driver.execute_script("arguments[0].click();", orders[index])
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.ORDER_DETAILS_POPUP))
    
    @allure.step("Проверка отображения модального окна с деталями заказа")
    def is_order_details_displayed(self):
        return self.is_visible(OrderPageLocators.ORDER_DETAILS_POPUP)

    @allure.step("Получение значения счётчика 'Выполнено за всё время'")
    def get_completed_all_time(self):
        return int(self.get_text(OrderPageLocators.COMPLETED_ALL_TIME))
    
    @allure.step("Получение значения счётчика 'Выполнено за сегодня'")
    def get_completed_today(self):
        return int(self.get_text(OrderPageLocators.COMPLETED_TODAY))
    
    @allure.step("Получение списка номеров заказов из раздела 'В работе'")
    def get_order_in_work_text(self):
        work_orders = self.wait.until(EC.visibility_of_all_elements_located(OrderPageLocators.ORDERS_IN_WORK))
        numbers = []
        for order in work_orders:
            text = order.text
            match = re.search(r'\d+', text)
            if match:
                numbers.append(int(match.group()))
            return numbers
    
    @allure.step("Получение всех номеров заказов, отображаемых в ленте")
    def get_all_order_numbers(self):
        # Возвращает список номеров заказов, отображаемых в ленте
        order_elements = self.wait.until(EC.visibility_of_all_elements_located(OrderPageLocators.ORDER_CARD))
        numbers = []
        for el in order_elements:
            try:
                number_elem = el.find_element(By.CLASS_NAME, "text_type_digits-default")
                text = number_elem.text
                num = int(text.replace("#", ""))
                numbers.append(num)
            except:
                continue
        return numbers
    
    @allure.step("Обновление страницы ленты заказов")
    def refresh(self):
        self.driver.refresh()
        self.wait.until(EC.visibility_of_element_located(OrderPageLocators.ORDER_CARD))