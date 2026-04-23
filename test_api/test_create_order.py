import pytest
import requests
from constants import STATUS_CODE_CREATED, STATUS_CODE_BAD_REQUEST, BASE_URL
import allure

@allure.title("Создание заказа")
class TestCreateOrder:


    @allure.title("Создание заказа с разными вариантами цвета")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"]])
    def test_create_order_with_different_colors(self, color):
        payload = {"firstName": "Test", "lastName": "User", "address": "Test Address", "metroStation": "1", "phone": "+79991234567", "rentTime": 1, "deliveryDate": "2024-01-01", "comment": "Test comment", "color": color}
        response = requests.post(f"{BASE_URL}/api/v1/orders", json=payload)
        assert response.status_code == STATUS_CODE_CREATED
        assert "track" in response.json()

    @allure.title("Создание заказа без указания цвета (поле color необязательное)")
    def test_create_order_without_color(self):
        payload = {"firstName": "Test", "lastName": "User", "address": "Test Address", "metroStation": "1", "phone": "+79991234567", "rentTime": 1, "deliveryDate": "2024-01-01", "comment": "Test comment"}
        response = requests.post(f"{BASE_URL}/api/v1/orders", json=payload)
        assert response.status_code == STATUS_CODE_CREATED
        assert "track" in response.json()

    @allure.title("Попытка создания заказа с отсутствующими обязательными полями")
    def test_create_order_missing_required_fields(self):
        payload = {}
        response = requests.post(f"{BASE_URL}/api/v1/orders", json=payload)
        assert response.status_code == STATUS_CODE_BAD_REQUEST

