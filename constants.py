# Базовый URL API
BASE_URL = 'https://qa-scooter.praktikum-services.ru'

#Таймауты
REQUEST_TIMEOUT = 10 # секунд


#Коды HTTP-статусов
STATUS_CODE_OK = 200
STATUS_CODE_CREATED = 201
STATUS_CODE_BAD_REQUEST = 400
STATUS_CODE_UNAUTHORIZED = 401
STATUS_CODE_NOT_FOUND = 404
STATUS_CODE_CONFLICT = 409
STATUS_CODE_METHOD_NOT_ALLOWED = 405

#Цвета для заказов
ORDER_COLORS = ['BLACK', 'GREY', ['BLACK', 'GREY']]

#Сообщения об ошибках
ERROR_MISSING_FIELD = 'Required field is missing'
ERROR_INVALID_DATA = 'Invalid data format'


#Настройки для генерации тестовых данных
LOGIN_LENGTH = 10
PASSWORD_LENGTH = 10
NAME_LENGTH = 10