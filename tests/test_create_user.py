import allure
from data.data import Data


@allure.feature("Создание пользователя")
class TestCreateUser:
    @allure.title("Создание уникального пользователя")
    def test_create_unique_user_success(self, api_client):
        email = api_client.generate_unique_email()

        response = api_client.register_user(
            email,
            Data.DEFAULT_PASSWORD,
            Data.DEFAULT_NAME
        )

        assert response.status_code == 200
        assert response.json()["success"] == True
        assert "accessToken" in response.json()

        # Cleanup
        token = response.json()["accessToken"]
        api_client.delete_user(token)

    @allure.title("Создание пользователя, который уже зарегистрирован")
    def test_create_existing_user_fail(self, registered_user, api_client):
        email, password, name, token = registered_user

        response = api_client.register_user(email, password, name)

        assert response.status_code == 403
        assert response.json()["success"] == False
        assert response.json()["message"] == Data.ERROR_USER_EXISTS

    @allure.title("Создание пользователя без обязательного поля email")
    def test_create_user_without_email_fail(self, api_client):
        response = api_client.register_user("", Data.DEFAULT_PASSWORD, Data.DEFAULT_NAME)

        assert response.status_code == 403
        assert response.json()["success"] == False
        assert response.json()["message"] == Data.ERROR_REQUIRED_FIELDS

    @allure.title("Создание пользователя без обязательного поля password")
    def test_create_user_without_password_fail(self, api_client):
        email = api_client.generate_unique_email()
        response = api_client.register_user(email, "", Data.DEFAULT_NAME)

        assert response.status_code == 403
        assert response.json()["success"] == False

    @allure.title("Создание пользователя без обязательного поля name")
    def test_create_user_without_name_fail(self, api_client):
        email = api_client.generate_unique_email()
        response = api_client.register_user(email, Data.DEFAULT_PASSWORD, "")

        assert response.status_code == 403
        assert response.json()["success"] == False
