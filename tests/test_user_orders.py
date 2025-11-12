import allure
import pytest
from data.data import Data

@allure.feature("Получение заказов пользователя")
class TestGetUserOrders:
    @allure.title("Получение заказов авторизованного пользователя")
    def test_get_orders_with_auth(self, registered_user, api_client):
        email, password, name, token = registered_user

        response = api_client.get_user_orders(token)

        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "orders" in response.json()

    @allure.title("Получение заказов неавторизованного пользователя")
    def test_get_orders_without_auth_fail(self, api_client):
        response = api_client.get_user_orders()

        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == Data.ERROR_UNAUTHORIZED