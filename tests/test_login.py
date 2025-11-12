import allure
from data.data import Data


@allure.feature("Логин пользователя")
class TestLoginUser:
    @allure.title("Логин под существующим пользователем")
    def test_login_existing_user_success(self, registered_user, api_client):
        email, password, name, token = registered_user

        response = api_client.login_user(email, password)

        assert response.status_code == 200
        assert response.json()["success"] == True
        assert response.json()["user"]["email"] == email
        assert response.json()["user"]["name"] == name

    @allure.title("Логин с неверным email")
    def test_login_with_wrong_email_fail(self, api_client):
        response = api_client.login_user("wrong@email.com", Data.DEFAULT_PASSWORD)

        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == Data.ERROR_INCORRECT_CREDENTIALS

    @allure.title("Логин с неверным паролем")
    def test_login_with_wrong_password_fail(self, registered_user, api_client):
        email, password, name, token = registered_user

        response = api_client.login_user(email, "wrong_password")

        assert response.status_code == 401
        assert response.json()["success"] == False
        assert response.json()["message"] == Data.ERROR_INCORRECT_CREDENTIALS