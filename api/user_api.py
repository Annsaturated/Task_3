import requests
import random
import string

BASE_URL = "https://stellarburgers.education-services.ru/api"

class UserAPI:
    @staticmethod
    def generate_random_user():
        # Генерируем email: 8 случайных букв + @mail.ru
        email_chars = ''
        for _ in range(8):
            email_chars += random.choice(string.ascii_lowercase)
        email = email_chars + '@mail.ru'

        # Генерируем пароль: 10 случайных букв и цифр
        password_chars = ''
        for _ in range(10):
            password_chars += random.choice(string.ascii_letters + string.digits)
        password = password_chars

        # Генерируем имя: 6 случайных букв
        name_chars = ''
        for _ in range(6):
            name_chars += random.choice(string.ascii_letters)
        name = name_chars

        return {"email": email, "password": password, "name": name}

    @staticmethod
    def create_random_user():
        #Генерирует и регистрирует пользователя через API, возвращает данные с токеном
        user_data = UserAPI.generate_random_user()
        response = requests.post(f"{BASE_URL}/auth/register", json=user_data)
        if response.status_code == 200:
            token = response.json().get("accessToken")
            return {**user_data, "token": token}
        else:
            raise Exception(f"Failed to create user: {response.text}")

    @staticmethod
    def delete_user(token):
        requests.delete(f"{BASE_URL}/auth/user", headers={"Authorization": token})