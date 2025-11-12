import allure
import pytest
from data.data import Data


@allure.feature("Создание заказа")
class TestCreateOrder:
    @allure.title("Создание заказа с авторизацией и ингредиентами")
    def test_create_order_with_auth_and_ingredients(self, registered_user, api_client):
        email, password, name, token = registered_user

        # Получаем актуальные ингредиенты
        ingredients_response = api_client.get_ingredients()
        assert ingredients_response.status_code == 200

        ingredients = ingredients_response.json()["data"]
        if ingredients:
            # Берем первые 2 ингредиента
            ingredient_ids = [ingredients[0]["_id"], ingredients[1]["_id"]]

            response = api_client.create_order(ingredient_ids, token)

            assert response.status_code == 200
            assert response.json()["success"] == True
            assert "order" in response.json()

    @allure.title("Создание заказа без авторизации с ингредиентами")
    def test_create_order_without_auth_with_ingredients(self, api_client):
        ingredients_response = api_client.get_ingredients()
        assert ingredients_response.status_code == 200

        ingredients = ingredients_response.json()["data"]
        if ingredients:
            ingredient_ids = [ingredients[0]["_id"]]
            response = api_client.create_order(ingredient_ids)

            assert response.status_code == 200
            assert response.json()["success"] == True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_without_ingredients_fail(self, registered_user, api_client):
        email, password, name, token = registered_user

        response = api_client.create_order([], token)

        assert response.status_code == 400
        assert response.json()["success"] == False
        assert response.json()["message"] == Data.ERROR_INGREDIENTS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_with_invalid_ingredient_hash_fail(self, registered_user, api_client):
        email, password, name, token = registered_user

        response = api_client.create_order(Data.INVALID_INGREDIENTS, token)
        assert response.status_code in [400, 500]
        assert response.json()["success"] == False


