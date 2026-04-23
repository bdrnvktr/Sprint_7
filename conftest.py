import pytest
import requests
from helpers import register_new_courier_and_return_login_password, delete_courier

@pytest.fixture
def create_courier():
    # Фикстура для создания курьера перед тестом и удаления после
    courier_data = register_new_courier_and_return_login_password()
    yield courier_data
    # Удаление курьера после теста
    if courier_data:
        # Получаем ID курьера через логин
        login, password = courier_data[0], courier_data[1]
        response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier/login',
                             data={'login': login, 'password': password})
        if response.status_code == 200:
            courier_id = response.json().get('id')
            if courier_id:
                delete_courier(courier_id)