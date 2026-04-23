from selenium.webdriver.common.by import By

class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    LOGIN_BTN = (By.XPATH, "//button[text()='Войти']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")
  
class ForgotPasswordPageLocators:
    EMAIL_INPUT = (By.NAME, "name")   
    RESTORE_BTN = (By.XPATH, "//button[text()='Восстановить']")

class AccountPageLocators:
    ORDER_HISTORY_LINK = (By.XPATH, "//a[text()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    PROFILE_LINK = (By.XPATH, "//a[text()='Профиль']")

class MainPageLocators:
    CONSTRUCTOR_BTN = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BTN = (By.XPATH, "//a[contains(@href, '/feed')]")
    INGREDIENT = (By.XPATH, "//div[contains(@class, 'BurgerIngredient_ingredient')]")
    PLACE_ORDER_BTN = (By.XPATH, "//button[text()='Оформить заказ']")
    PERSONAL_ACCOUNT_BTN = (By.XPATH, "//a[contains(@href, '/account')]")
    CONSTRUCTOR_AREA = (By.CSS_SELECTOR, "[class*='BurgerConstructor']")
    MODAL_POPUP = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    MODAL_CLOSE_BUTTON = (By.XPATH, "//button[contains(@class, 'Modal_modal__close')]")
    BUN_COUNTER = (By.CSS_SELECTOR, "p[class*='counter_counter__num']")
    ORDER_NUMBER_MODAL = (By.XPATH, '//*[@id="root"]/div/section/div[1]/div/h2')
    ORDER_NUMBER_MODAL_ALT = (By.XPATH, "//div[contains(@class, 'Modal_modal__container')]//h2[2]")
    
class OrderPageLocators:
    ORDER_CARD = (By.CSS_SELECTOR, "ul li a[href*='/feed/']")
    ORDER_DETAILS_POPUP = (By.CSS_SELECTOR, "section[class*='Modal_modal_opened'] div[class*='Modal_modal__container']")
    COMPLETED_ALL_TIME = (By.XPATH, "//p[text()='Выполнено за все время:']/following-sibling::p")
    COMPLETED_TODAY = (By.XPATH, "//p[text()='Выполнено за сегодня:']/following-sibling::p")
    ORDERS_IN_WORK = (By.CSS_SELECTOR, "ul[class*='OrderFeed_orderListReady'] li")
    FEED_TITLE = (By.XPATH, "//h1[text()='Лента заказов']")

class ResetPasswordPageLocators:
    PASSWORD_FIELD = (By.XPATH, "//fieldset[1]//input")
    SHOW_PASSWORD_ICON = (By.CSS_SELECTOR, ".input__icon")
    PASSWORD_INPUT_ACTIVE = (By.XPATH, "//form//fieldset[1]/div/div")
    FIELD_CONTAINER = (By.XPATH, "//fieldset[1]/div/div")

