import requests
import random
import string
import pytest
from faker import Faker

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
class Generate:

# генерируем логин, пароль и имя пользователя
    @staticmethod
    def generate_user_data():
        fake = Faker()
        email = fake.email()
        password = fake.password()
        name = fake.name()
        return { "email": email, 
                "password": password, 
                "name": name, 
                }
# собираем тело запроса
    @classmethod
    def valid_user_payload(cls):
        data_user = cls.generate_user_data()
        payload = {
            "email":data_user["email"],
            "password":data_user["password"],
            "name":data_user["name"],
        }
        return payload