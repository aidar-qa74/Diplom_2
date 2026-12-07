
import pytest

from user_api import UserPage
from generate_data_user import Generate

@pytest.fixture
def valid_user_data():

    #Данные нового пользователя — без регистрации на сервере
    return Generate.valid_user_payload()

@pytest.fixture
def valid_log_in_payload():

    valid_user_payload = Generate.valid_user_payload()
    response = UserPage.create_user(valid_user_payload)
    token = response.json()["accessToken"]
    headers = {'Authorization': token}
    yield valid_user_payload, headers

    UserPage.delete_user(headers)
