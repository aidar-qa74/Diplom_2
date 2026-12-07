class Urls:

    MAIN_PAGE_URL = 'https://stellarburgers.education-services.ru' #Основная ссылка

    CREATE_USER = MAIN_PAGE_URL + '/api/auth/register'  #POST-запрос. Создание пользователя
    LOGIN_USER = MAIN_PAGE_URL +'/api/auth/login'   #POST-запрос. Логин пользователя
    CREATE_ORDER = MAIN_PAGE_URL +'/api/orders'  #POST-запрос. Создание заказа
    DELETE_USER = MAIN_PAGE_URL +'/api/auth/user' #DELETE-запрос. Удаление пользователя

class HttpStatusCode:

    HTTP_STATUS_OK = 200           # универсальный статус удачного запроса
    HTTP_STATUS_BAD_REQUEST = 400  # только статус 400 для некорректных запросов
    HTTP_STATUS_CODE_FORBIDDEN = 403 #статус 403 "Запрещено"
    HTTP_STATUS_UNAUTHORIZED = 401
    HTTP_STATUS_INTERNAL_SERVER_ERROR = 500  

class ErrorMessages:

    ERROR_MESSAGE_LOGIN_DUPLICATE = "User already exists"
    ERROR_MESSAGE_MISSING_FIELDS_CREATE_USER = "Email, password and name are required fields"
    ERROR_MESSAGE_INCORRECT_FIELDS_LOG_IN_USER = "email or password are incorrect"
    ERROR_MESSAGE_INTERNAL_SERVER_ERROR = "Internal Server Error"
    
class Ingredients:

    correct_igredient_hash = {"ingredients": [
                "6ae327a87e8698001b542b38",
                "6ae327a87e8698001b542b3f" ]}
    incorrrect_ingredient_hash = {"ingredients": [
                "6ae327a87e8698001b542b382",
                "6ae327a87e8698001b542b3fa" ]}
