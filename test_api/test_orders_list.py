import pytest
import requests
from constants import STATUS_CODE_OK, STATUS_CODE_NOT_FOUND, BASE_URL
from helpers import register_new_courier_and_return_login_password, create_order
import allure

@allure.title("Получение списка заказов")
class TestOrdersList:

    @allure.title("Получение полного списка заказов без фильтров")
    def test_get_orders_list_all(self):
        response = requests.get(f"{BASE_URL}/api/v1/orders")
        assert response.status_code == STATUS_CODE_OK
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)

    @allure.title("Получение заказов по ID курьера")
    def test_get_orders_by_courier_id(self, create_courier):
        login, password = create_courier[0], create_courier[1]
        login_response = requests.post(f"{BASE_URL}/api/v1/courier/login", json={"login": login, "password": password})
        assert login_response.status_code == STATUS_CODE_OK
        courier_id = login_response.json().get("id")
        assert courier_id is not None
        order_payload = {"firstName": "Test", "lastName": "User", "address": "Test Address", "metroStation": "1", "phone": "+79991234567", "rentTime": 1, "deliveryDate": "2024-01-01", "courierId": courier_id}
        create_order_response = requests.post(f"{BASE_URL}/api/v1/orders", json=order_payload)
        assert create_order_response.status_code == 201
        created_order = create_order_response.json()
        order_id = created_order.get("id") or created_order.get("orderId") or created_order.get("_id")
        assert order_id is not None
        response = requests.get(f"{BASE_URL}/api/v1/orders", params={"courierId": courier_id})
        assert response.status_code == STATUS_CODE_OK
        orders = response.json()["orders"]
        matching_orders = [order for order in orders if order.get("id") == order_id or order.get("orderId") == order_id]
        assert len(matching_orders) > 0

    @allure.title("Получение заказов с фильтрами (станция метро, лимит, пагинация)")
    def test_get_orders_with_filters(self):
        response = requests.get(f"{BASE_URL}/api/v1/orders", params={"nearestStation": '["1", "2"]', "limit": 10, "page": 0})
        assert response.status_code == STATUS_CODE_OK
        assert "orders" in response.json()
        assert len(response.json()["orders"]) <= 10

    @allure.title("Попытка получения заказов несуществующего курьера (ожидаем 404 Not Found)")
    def test_get_orders_nonexistent_courier(self):
        response = requests.get(f"{BASE_URL}/api/v1/orders", params={"courierId": 999999})
        assert response.status_code == STATUS_CODE_NOT_FOUND