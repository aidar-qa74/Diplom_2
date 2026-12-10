import allure
import pytest
import requests

from data import HttpStatusCode, Urls, Ingredients, ErrorMessages

class TestCreateOrder:

    @allure.title("Создание заказа авторизованным пользователем")
    @allure.description("создание заказа с ингредиентами")

    def test_create_order(self, valid_log_in_payload):
        payload, headers  = valid_log_in_payload
        
        response = requests.post(Urls.CREATE_ORDER, headers = headers, data=Ingredients.correct_igredient_hash, timeout=30)
        assert response.status_code == HttpStatusCode.HTTP_STATUS_OK and response.json()["success"] is True

    @allure.title("Создание заказа не авторизованным пользователем")
    def test_create_order_no_auth(self):

        response = requests.post(Urls.CREATE_ORDER, headers = None, data=Ingredients.correct_igredient_hash, timeout=30)
        assert response.status_code == HttpStatusCode.HTTP_STATUS_OK and response.json()["success"] is True
        
    @allure.title("Создание заказа без ингредиента")
    def test_crete_order_no_ingredients(self):

        response = requests.post(Urls.CREATE_ORDER, timeout=30)
        assert response.status_code == HttpStatusCode.HTTP_STATUS_BAD_REQUEST and response.json()["success"] is False

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_invalid_hash(self):
        
        response = requests.post(Urls.CREATE_ORDER, headers=None, data=Ingredients.incorrrect_ingredient_hash, timeout = 30)
        assert response.status_code == HttpStatusCode.HTTP_STATUS_INTERNAL_SERVER_ERROR and  ErrorMessages.ERROR_MESSAGE_INTERNAL_SERVER_ERROR in response.text
    
        

