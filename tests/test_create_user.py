import allure
import pytest

from data import REQUIRED_FIELDS_MESSAGE, SUCCESS, USER_ALREADY_EXISTS_MESSAGE
from helpers import register_user


@allure.feature("User registration")
class TestCreateUser:
    @allure.title("Create a unique user")
    def test_create_unique_user(self, user_data, user_tokens_for_cleanup):
        response = register_user(user_data)
        response_body = response.json()
        access_token = response_body.get("accessToken")
        if access_token:
            user_tokens_for_cleanup.append(access_token)

        assert {
            "status_code": response.status_code,
            "success": response_body.get("success"),
            "email": response_body.get("user", {}).get("email"),
            "name": response_body.get("user", {}).get("name"),
            "has_access_token": bool(access_token),
            "has_refresh_token": bool(response_body.get("refreshToken")),
        } == {
            "status_code": 200,
            "success": SUCCESS,
            "email": user_data["email"],
            "name": user_data["name"],
            "has_access_token": True,
            "has_refresh_token": True,
        }

    @allure.title("Cannot create a user who is already registered")
    def test_create_existing_user(self, registered_user):
        response = register_user(registered_user["data"])

        assert (response.status_code, response.json()) == (
            403,
            {
                "success": False,
                "message": USER_ALREADY_EXISTS_MESSAGE,
            },
        )

    @allure.title("Cannot create a user without the required field: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_without_required_field(self, user_data, missing_field):
        user_data.pop(missing_field)
        response = register_user(user_data)

        assert (response.status_code, response.json()) == (
            403,
            {
                "success": False,
                "message": REQUIRED_FIELDS_MESSAGE,
            },
        )
