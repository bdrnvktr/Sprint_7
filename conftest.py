import pytest
import requests
from helpers import register_new_courier_and_return_login_password, delete_courier_by_login_password

@pytest.fixture
def create_courier():
    courier_data = register_new_courier_and_return_login_password()
    yield courier_data
    if courier_data:
        login, password = courier_data[0], courier_data[1]
        delete_courier_by_login_password(login, password)