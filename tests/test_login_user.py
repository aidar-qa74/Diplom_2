import allure
import pytest

from user_api import UserPage
from data import HttpStatusCode, ErrorMessages

class TestLoginUser:

    @allure.title("Пользователь может авторизоваться")
    def test_login_user_success(self, valid_log_in_payload):
        
        payload, headers = valid_log_in_payload
        response = UserPage.log_in_user(payload)
        assert response.status_code == HttpStatusCode.HTTP_STATUS_OK and response.json()["success"] is True


    @pytest.mark.parametrize('invalid_data', ['email','password'])
    @allure.title("Система вернёт ошибку, если неправильно указать: {invalid_data}")
    @allure.description("если авторизоваться под несуществующим пользователем, запрос возвращает ошибку")
    def test_invalid_data_login_user_error_forbidden(self, valid_log_in_payload, invalid_data):

        payload, headers = valid_log_in_payload
        invalid_payload = payload.copy()
        invalid_payload[invalid_data] = 'неверные данные'

        response = UserPage.log_in_user(invalid_payload)
        
        assert response.status_code == HttpStatusCode.HTTP_STATUS_UNAUTHORIZED and response.json()['message'] == ErrorMessages.ERROR_MESSAGE_INCORRECT_FIELDS_LOG_IN_USER
