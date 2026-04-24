import requests
import random
import string
from constants import BASE_URL
from utils import generate_random_string

def register_new_courier_and_return_login_password():
    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)

    # возвращаем список
    return login_pass 


def delete_courier_by_login_password(login, password):
    response = requests.post(
        f'{BASE_URL}/api/v1/courier/login',
        data={'login': login, 'password': password}
    )
    if response.status_code == 200:
        courier_id = response.json().get('id')
        if courier_id:
            delete_response = requests.delete(f'{BASE_URL}/api/v1/courier/{courier_id}')
            return delete_response
    return None

def create_order(color=None):
    # Создаёт заказ с указанным цветом или без цвета. Возвращает ответ сервера
    payload = {}
    if color:
        payload['color'] = color

    response = requests.post(f'{BASE_URL}/api/v1/orders', json=payload)
    return response


def accept_order(order_id, courier_id):
    # Привязывает заказ к курьеру через эндпоинт /api/v1/orders/accept/:id
    url = f"{BASE_URL}/api/v1/orders/accept/{order_id}"
    params = {"courierId": courier_id}
    response = requests.put(url, params=params)
    return response

def get_order_by_track(track_number):
    # Получает полный заказ по трекинговому номеру
    response = requests.get(f"{BASE_URL}/api/v1/orders/track", params={"t": track_number})
    return response