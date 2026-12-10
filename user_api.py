import requests
import allure

from data import Urls


class UserPage:

    @staticmethod
    @allure.step("Создание пользователя")
    def create_user(payload):
        # отправляем запрос на регистрацию пользователя и сохраняем ответ в переменную response
        response = requests.post(Urls.CREATE_USER, data=payload, timeout=20) 
        return response

    @staticmethod
    @allure.step("Авторизация пользователя")
    def log_in_user(payload):
        # отправляем запрос на авторизацию пользователя и сохраняем ответ в переменную response
        response = requests.post(Urls.LOGIN_USER, data=payload, timeout=20)
        return response

    @staticmethod
    @allure.step("Удаление, созданного пользователя для теста")
    def delete_user(token):
        requests.post(Urls.DELETE_USER, headers = token)
