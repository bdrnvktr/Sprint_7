import requests
from constants import BASE_URL
import allure


class BaseTest:
    
    @staticmethod
    @allure.step("Проверка статуса кода ответа: ожидаемый {expected_code}, фактический {response.status_code}")
    def assert_status_code(response, expected_code):
        assert response.status_code == expected_code

    @staticmethod
    @allure.step("Проверка тела ответа: ожидаемое {expected_body}, фактическое {response.json()}")
    def assert_response_body(response, expected_body):
        assert response.json() == expected_body

    @staticmethod
    @allure.step("Проверка наличия поля '{field_name}' в ответе")
    def assert_field_in_response(response, field_name):
        json_response = response.json()
        assert field_name in json_response

    @staticmethod
    @allure.step("Проверка значения поля '{field_name}': ожидаемое '{expected_value}', фактическое '{json_response.get(field_name)}'")
    def assert_field_value(response, field_name, expected_value):
        json_response = response.json()
        assert json_response.get(field_name) == expected_value

    @staticmethod
    @allure.step("Проверка успешного ответа (наличие поля 'ok': true)")
    def assert_success_response(response):
        json_response = response.json()
        assert 'ok' in json_response
        assert json_response['ok'] is True

    @staticmethod
    @allure.step("Извлечение значения поля '{field_name}' из ответа")
    def get_field_from_response(response, field_name):
        json_response = response.json()
        return json_response.get(field_name)