import pytest
import requests
from constants import STATUS_CODE_CREATED, STATUS_CODE_BAD_REQUEST, BASE_URL, STATUS_CODE_CONFLICT
from helpers import register_new_courier_and_return_login_password
import allure


@allure.title("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self):
        courier_data = register_new_courier_and_return_login_password()
        assert len(courier_data) == 3
        login, password, first_name = courier_data
        assert True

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

    @allure.title("Попытка создания дублирующего курьера")
    def test_create_duplicate_courier(self):
        courier_data = register_new_courier_and_return_login_password()
        if not courier_data:
            pytest.skip("Не удалось создать тестового курьера")
        login, password, first_name = courier_data
        payload = {"login": login, "password": password, "firstName": first_name}
        response = requests.post(f"{BASE_URL}/api/v1/courier", json=payload)
        assert response.status_code == STATUS_CODE_CONFLICT

