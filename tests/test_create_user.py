import allure
import pytest
import requests

from data import REQUIRED_FIELDS_MESSAGE, SUCCESS, USER_ALREADY_EXISTS_MESSAGE
from helpers import attach_response
from urls import REGISTER_USER_URL


@allure.feature("User registration")
class TestCreateUser:
    @allure.title("Create a unique user")
    def test_create_unique_user(self, user_data, user_tokens_for_cleanup):
        with allure.step("Register a unique user"):
            response = requests.post(REGISTER_USER_URL, json=user_data, timeout=10)
            attach_response(response)

        with allure.step("Check the successful registration response"):
            response_body = response.json()
            access_token = response_body["accessToken"]
            user_tokens_for_cleanup.append(access_token)

            assert response.status_code == 200
            assert response_body["success"] is SUCCESS
            assert response_body["user"]["email"] == user_data["email"]
            assert response_body["user"]["name"] == user_data["name"]
            assert access_token
            assert response_body["refreshToken"]

    @allure.title("Cannot create a user who is already registered")
    def test_create_existing_user(self, registered_user):
        with allure.step("Register the same user again"):
            response = requests.post(
                REGISTER_USER_URL, json=registered_user["data"], timeout=10
            )
            attach_response(response)

        with allure.step("Check the duplicate registration error"):
            assert response.status_code == 403
            assert response.json() == {
                "success": False,
                "message": USER_ALREADY_EXISTS_MESSAGE,
            }

    @allure.title("Cannot create a user without the required field: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, user_data, missing_field):
        user_data.pop(missing_field)

        with allure.step(f"Register a user without {missing_field}"):
            response = requests.post(REGISTER_USER_URL, json=user_data, timeout=10)
            attach_response(response)

        with allure.step("Check the missing required field error"):
            assert response.status_code == 403
            assert response.json() == {
                "success": False,
                "message": REQUIRED_FIELDS_MESSAGE,
            }
