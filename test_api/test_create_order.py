import pytest
import requests
from constants import STATUS_CODE_CREATED, STATUS_CODE_BAD_REQUEST, BASE_URL
import allure

@allure.title("Создание заказа")
class TestCreateOrder:


    @allure.title("Создание заказа с разными вариантами цвета")
    @allure.title("Создание заказа с разными вариантами цвета (включая отсутствие цвета)")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], []])
    def test_create_order_with_different_colors(self, color):
        payload = {
            "firstName": "Test",
            "lastName": "User",
            "address": "Test Address",
            "metroStation": "1",
            "phone": "+79991234567",
            "rentTime": 1,
            "deliveryDate": "2024-01-01",
            "comment": "Test comment"
        }
        if color:  # Добавляем поле color только если массив не пустой
            payload["color"] = color
        response = requests.post(f"{BASE_URL}/api/v1/orders", json=payload)
        assert response.status_code == STATUS_CODE_CREATED
        assert "track" in response.json()

    @allure.title("Попытка создания заказа с отсутствующим обязательным полем: {field_name}")
    @pytest.mark.parametrize("field_name, field_value", [
        ("firstName", None),
        ("lastName", None),
        ("address", None),
        ("metroStation", None),
        ("phone", None),
        ("rentTime", None),
        ("deliveryDate", None),
        ("comment", None)
    ])
    def test_create_order_missing_required_fields(self, field_name, field_value):
        payload = {
            "firstName": "Test",
            "lastName": "User",
            "address": "Test Address",
            "metroStation": "1",
            "phone": "+79991234567",
            "rentTime": 1,
            "deliveryDate": "2024-01-01",
            "comment": "Test comment"
        }
        if field_value is None:
            payload.pop(field_name)
        response = requests.post(f"{BASE_URL}/api/v1/orders", json=payload)
        assert response.status_code == STATUS_CODE_BAD_REQUEST
        json_response = response.json()
        assert "message" in json_response, "В ответе отсутствует поле 'message' с описанием ошибки"
        message = json_response["message"]
        assert isinstance(message, str), "Поле 'message' должно быть строкой"
        assert len(message) > 0, "Сообщение об ошибке не должно быть пустым"
        assert field_name in message or field_name.lower() in message.lower(), \
            f"В сообщении об ошибке не упоминается отсутствующее поле '{field_name}': {message}"
