markdown

# Автотесты для Stellar Burgers

Проект с автоматическими тестами для веб-приложения [Stellar Burgers](https://stellarburgers.education-services.ru/).  
Тесты покрывают функциональность восстановления пароля, личного кабинета, основного функционала и ленты заказов.

## Технологии

- Python 3.14
- pytest 7.4.0
- Selenium WebDriver
- Allure (отчётность)
- WebDriver Manager (автоматическое управление драйверами)
- Requests (API для создания пользователей и заказов)

## Структура проекта
stellarburgers_tests/
├── api/ # API-клиенты
│ ├── order_api.py # Создание заказов через API
│ └── user_api.py # Регистрация и удаление пользователей
├── locators/ # Локаторы элементов
│ └── locators.py
├── pages/ # Page Object Model
│ ├── base_page.py # Базовый класс с общими методами
│ ├── account_page.py # Личный кабинет
│ ├── forgot_password_page.py
│ ├── login_page.py
│ ├── main_page.py # Главная страница (конструктор)
│ ├── order_page.py # Лента заказов
│ └── reset_password_page.py
├── tests/ # Тесты
│ ├── test_account.py
│ ├── test_main_functionality.py
│ ├── test_order_feed.py
│ └── test_password_recovery.py
├── conftest.py # Фикстуры и настройки браузеров
├── requirements.txt
└── README.md

text

# Запуск с сохранением результатов
python -m pytest tests/ --alluredir=allure_results

# Генерация и открытие отчёта
allure serve allure_results

Описание тестов
Файл	Сценарии
test_password_recovery.py	Переход на страницу восстановления, ввод почты, клик по кнопке «Восстановить», проверка подсветки поля пароля после клика на иконку «глаз»
test_account.py	Переход в личный кабинет, переход в историю заказов, выход из аккаунта
test_main_functionality.py	Переходы между конструктором и лентой, открытие/закрытие попапа ингредиента, увеличение счётчика при добавлении ингредиента, оформление заказа авторизованным пользователем
test_order_feed.py	Открытие попапа заказа, отображение заказов пользователя в ленте, увеличение счётчиков «Выполнено за всё время» и «за сегодня», появление номера заказа в разделе «В работе»

Особенности
Тесты независимы: каждый создаёт своего пользователя через API.

Поддерживаются два браузера: Chrome и Firefox.

Для добавления ингредиентов используется drag-and-drop 

Номер заказа извлекается из модального окна после оформления.

Все локаторы вынесены в locators/locators.py.

Требования к окружению
Установленные браузеры: Google Chrome, Mozilla Firefox.

Python 3.14+ (или совместимая версия).

Доступ в интернет для скачивания драйверов через WebDriver Manager.