import pytest
import requests
from constants import STATUS_CODE_OK, STATUS_CODE_BAD_REQUEST, BASE_URL, STATUS_CODE_NOT_FOUND
from helpers import register_new_courier_and_return_login_password
import allure


@allure.title("Логин курьера")
class TestCourierLogin:

    @allure.title("Успешная авторизация курьера")
    def test_courier_login_success(self, create_courier):
        login, password = create_courier[0], create_courier[1]
        response = requests.post(f"{BASE_URL}/api/v1/courier/login", json={"login": login, "password": password})
        assert response.status_code == STATUS_CODE_OK
        assert "id" in response.json()

    @allure.title("Авторизация с неверными учётными данными")
    def test_courier_login_wrong_credentials(self):
        response = requests.post(f"{BASE_URL}/api/v1/courier/login", json={"login": "wrong_login", "password": "wrong_pass"})
        assert response.status_code in [STATUS_CODE_NOT_FOUND]

    @allure.title("Попытка авторизации с пустым обязательным полем")
    @pytest.mark.parametrize("empty_field", ["login", "password"])
    def test_courier_login_empty_field(self, empty_field):
        data = {"login": "test", "password": "test"}
        data[empty_field] = ""
        response = requests.post(f"{BASE_URL}/api/v1/courier/login", json=data)
        assert response.status_code == STATUS_CODE_BAD_REQUEST

