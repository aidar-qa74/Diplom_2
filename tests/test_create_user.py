import allure
import pytest

from user_api import UserPage
from data import HttpStatusCode, ErrorMessages

class TestCreateUser:
    
    @allure.title('Пользователя можно создать, успешный запрос возвращает правильный код')
    def test_create_user_success(self,valid_user_data):
    
        response  = UserPage.create_user(valid_user_data)
        assert response.status_code == HttpStatusCode.HTTP_STATUS_OK and response.json()["success"] is True

    @allure.title('Нельзя создать 2 одинаковых пользователей')
    @allure.description('Ecли создать пользователя с логином, который уже есть, возвращается ошибка')
    def test_create_user_with_user_already_exists_error(self, valid_log_in_payload):

        payload, headers = valid_log_in_payload
        response_user_duplicate = UserPage.create_user(payload)

        assert response_user_duplicate.status_code == HttpStatusCode.HTTP_STATUS_CODE_FORBIDDEN and response_user_duplicate.json()["message"] == ErrorMessages.ERROR_MESSAGE_LOGIN_DUPLICATE

    @pytest.mark.parametrize('empty_fields', ['email', 'password', 'name'])
    @allure.title('Чтобы создать пользователя, нужно передать в ручку все обязательные поля, проверка пустого поля: {empty_fields}')
    @allure.description('Если одного из полей нет, запрос возвращает ошибку')
    def test_create_user_with_empty_fields_error(self,valid_log_in_payload, empty_fields):
        #Удаление одного из полей
        payload, _ = valid_log_in_payload
        payload.pop(empty_fields)
        response = UserPage.create_user(payload)
        assert response.status_code == HttpStatusCode.HTTP_STATUS_CODE_FORBIDDEN and response.json()["message"] == ErrorMessages.ERROR_MESSAGE_MISSING_FIELDS_CREATE_USER