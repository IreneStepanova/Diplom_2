import allure
import requests

from data import INVALID_CREDENTIALS_MESSAGE, SUCCESS
from helpers import attach_response
from urls import LOGIN_USER_URL


@allure.feature("User login")
class TestLoginUser:
    @allure.title("Log in as an existing user")
    def test_login_existing_user(self, registered_user):
        credentials = {
            "email": registered_user["data"]["email"],
            "password": registered_user["data"]["password"],
        }

        with allure.step("Log in with valid credentials"):
            response = requests.post(LOGIN_USER_URL, json=credentials, timeout=10)
            attach_response(response)

        with allure.step("Check the successful login response"):
            response_body = response.json()
            assert response.status_code == 200
            assert response_body["success"] is SUCCESS
            assert response_body["user"]["email"] == credentials["email"]
            assert response_body["accessToken"]
            assert response_body["refreshToken"]

    @allure.title("Cannot log in with an incorrect email and password")
    def test_login_with_invalid_credentials(self, user_data):
        credentials = {
            "email": user_data["email"],
            "password": user_data["password"],
        }

        with allure.step("Log in with invalid credentials"):
            response = requests.post(LOGIN_USER_URL, json=credentials, timeout=10)
            attach_response(response)

        with allure.step("Check the invalid credentials error"):
            assert response.status_code == 401
            assert response.json() == {
                "success": False,
                "message": INVALID_CREDENTIALS_MESSAGE,
            }
