import pytest
import requests
from constants import STATUS_CODE_CREATED, STATUS_CODE_BAD_REQUEST, BASE_URL, STATUS_CODE_CONFLICT
import allure


@allure.title("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, create_courier):
        courier_data = create_courier
        login, password, first_name = courier_data
        assert len(courier_data) == 3
        response = requests.post(f"{BASE_URL}/api/v1/courier/login",json={"login": login, "password": password})
        assert response.status_code == 200
        json_response = response.json()
        assert "id" in json_response, "В ответе авторизации отсутствует поле 'id'"
        assert json_response["id"] is not None, "ID курьера не должен быть None"

    @allure.title("Попытка создания курьера с отсутствующим обязательным полем")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field(self, missing_field):
        login = "test_login"
        password = "test_pass"
        first_name = "Test Name"
        payload = {"login": login, "password": password, "firstName": first_name}
        payload.pop(missing_field)
        response = requests.post(f"{BASE_URL}/api/v1/courier", json=payload)
        assert response.status_code == STATUS_CODE_BAD_REQUEST
        json_response = response.json()
        assert json_response["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Попытка создания дублирующего курьера")
    def test_create_duplicate_courier(self, create_courier):
        existing_courier = create_courier
        login, password, first_name = existing_courier
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(f"{BASE_URL}/api/v1/courier", json=payload)
        assert response.status_code == STATUS_CODE_CONFLICT
        json_response = response.json()
        assert json_response["message"] == "Этот логин уже используется"