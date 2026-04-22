import allure
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage

@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Клик по кнопке показать/скрыть пароль делает поле активным — подсвечивает его")
    def test_show_password_highlights_field(self, driver, test_user):
        # Переход на страницу восстановления
        login_page = LoginPage(driver)
        login_page.open()
        login_page.click_forgot_password()

        # Ввод почты и нажатие «Восстановить»
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.enter_email(test_user["email"])
        forgot_page.click_restore_button()

        reset_page = ResetPasswordPage(driver)
        # Вводим новый пароль (обязательно!)
        reset_page.enter_new_password("NewPassword123")

        # На странице сброса пароля кликаем по иконке «глаз»
        reset_page = ResetPasswordPage(driver)
        reset_page.click_show_password_icon()

        # Проверяем, что поле пароля стало активным (подсветка)
        assert reset_page.is_password_field_highlighted(), "Поле не подсветилось"