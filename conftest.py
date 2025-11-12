import pytest
import requests
import uuid
from data.url import Url
from data.data import Data


class ApiClient:
    def __init__(self):
        self.endpoints = Url()

    def generate_unique_email(self, domain="test.ru"):
        return f"test_{uuid.uuid4().hex}@{domain}"

    def register_user(self, email, password, name):
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        return requests.post(self.endpoints.REGISTER, json=payload)

    def login_user(self, email, password):
        payload = {
            "email": email,
            "password": password
        }
        return requests.post(self.endpoints.LOGIN, json=payload)

    def delete_user(self, access_token):
        headers = {"Authorization": access_token}
        return requests.delete(self.endpoints.USER, headers=headers)

    def update_user(self, access_token, updated_data):
        headers = {"Authorization": access_token}
        return requests.patch(self.endpoints.USER, headers=headers, json=updated_data)

    def create_order(self, ingredients, access_token=None):
        payload = {"ingredients": ingredients}
        if access_token:
            headers = {"Authorization": access_token}
            return requests.post(self.endpoints.ORDERS, headers=headers, json=payload)
        else:
            return requests.post(self.endpoints.ORDERS, json=payload)

    def get_user_orders(self, access_token=None):
        if access_token:
            headers = {"Authorization": access_token}
            return requests.get(self.endpoints.ORDERS, headers=headers)
        else:
            return requests.get(self.endpoints.ORDERS)

    def get_ingredients(self):
        return requests.get(self.endpoints.INGREDIENTS)


@pytest.fixture
def api_client():
    return ApiClient()


@pytest.fixture
def user_data(api_client):
    email = api_client.generate_unique_email()
    password = Data.DEFAULT_PASSWORD
    name = Data.DEFAULT_NAME
    return email, password, name


@pytest.fixture
def registered_user(api_client, user_data):
    email, password, name = user_data
    response = api_client.register_user(email, password, name)
    assert response.status_code == 200
    token = response.json()["accessToken"]

    yield email, password, name, token

    # Cleanup - delete user after test
    api_client.delete_user(token)