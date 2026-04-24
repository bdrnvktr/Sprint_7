import pytest
import requests
from constants import STATUS_CODE_OK, STATUS_CODE_NOT_FOUND, BASE_URL, STATUS_CODE_CREATED
from helpers import register_new_courier_and_return_login_password, create_order, delete_courier_by_login_password, accept_order, get_order_by_track
import allure

@allure.title("Получение списка заказов")
class TestOrdersList:

    @allure.title("Получение полного списка заказов без фильтров")
    def test_get_orders_list_all(self):
        response = requests.get(f"{BASE_URL}/api/v1/orders")
        assert response.status_code == STATUS_CODE_OK
        json_response = response.json()
        assert "orders" in json_response
        assert type(json_response["orders"]) is list

    @allure.title("Получение заказов по ID курьера")
    def test_get_orders_by_courier_id(self, create_courier):
        courier_data = register_new_courier_and_return_login_password()
        login, password, first_name = courier_data[0], courier_data[1], courier_data[2]
        login_response = requests.post(f"{BASE_URL}/api/v1/courier/login", json={"login": login, "password": password})
        assert login_response.status_code == STATUS_CODE_OK
        json_login = login_response.json()
        courier_id = json_login["id"]
        order_response = create_order()
        assert order_response.status_code == STATUS_CODE_CREATED
        created_order = order_response.json()
        order_track = created_order["track"]
        get_order_response = get_order_by_track(order_track)
        assert get_order_response.status_code == STATUS_CODE_OK
        order_data = get_order_response.json()["order"]
        order_id = order_data["id"]
        accept_response = accept_order(order_id, courier_id)
        assert accept_response.status_code == STATUS_CODE_OK
        response = requests.get(f"{BASE_URL}/api/v1/orders", params={"courierId": courier_id})
        assert response.status_code == STATUS_CODE_OK
        json_response = response.json()
        orders = json_response["orders"]
        matching_orders = [order for order in orders if order["track"] == order_track]
        assert len(matching_orders) > 0

    @allure.title("Получение заказов с фильтрами (станция метро, лимит, пагинация)")
    def test_get_orders_with_filters(self):
        response = requests.get(f"{BASE_URL}/api/v1/orders", params={"nearestStation": '["1", "2"]', "limit": 10, "page": 0})
        assert response.status_code == STATUS_CODE_OK
        json_response = response.json()
        assert "orders" in json_response
        assert type(json_response["orders"]) is list
        assert len(json_response["orders"]) <= 10

    @allure.title("Попытка получения заказов несуществующего курьера (ожидаем 404 Not Found)")
    def test_get_orders_nonexistent_courier(self):
        courier_id = 999999
        response = requests.get(f"{BASE_URL}/api/v1/orders", params={"courierId": 999999})
        assert response.status_code == STATUS_CODE_NOT_FOUND
        json_response = response.json()
        assert "message" in json_response
        expected_message = f"Курьер с идентификатором {courier_id} не найден"
        assert json_response["message"] == expected_message