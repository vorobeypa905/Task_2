import allure
import pytest
from data.data import Data


@allure.feature("Изменение данных пользователя")
class TestUpdateUser:
    @allure.title("Изменение имени с авторизацией")
    def test_update_user_name_with_auth(self, registered_user, api_client):
        email, password, name, token = registered_user

        updated_data = {"name": Data.UPDATED_NAME}
        response = api_client.update_user(token, updated_data)

        assert response.status_code == 200
        assert response.json()["success"] == True
        assert response.json()["user"]["name"] == Data.UPDATED_NAME

    @allure.title("Изменение email с авторизацией")
    def test_update_user_email_with_auth(self, registered_user, api_client):
        email, password, name, token = registered_user
        new_email = api_client.generate_unique_email(Data.UPDATED_EMAIL_DOMAIN)

        updated_data = {"email": new_email}
        response = api_client.update_user(token, updated_data)

        assert response.status_code == 200
        assert response.json()["success"] == True
        assert response.json()["user"]["email"] == new_email

    @allure.title("Изменение пароля с авторизацией")
    def test_update_user_password_with_auth(self, registered_user, api_client):
        email, password, name, token = registered_user

        updated_data = {"password": "new_password_123"}
        response = api_client.update_user(token, updated_data)

        assert response.status_code == 200
        assert response.json()["success"] == True

    @allure.title("Изменение данных без авторизации")
    def test_update_user_without_auth_fail(self, api_client):
        updated_data = {"name": Data.UPDATED_NAME}

        # Создаем запрос без токена авторизации
        response = api_client.update_user(None, updated_data)

        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == Data.ERROR_UNAUTHORIZED