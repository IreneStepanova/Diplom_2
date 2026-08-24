import allure

from data import INVALID_CREDENTIALS_MESSAGE, SUCCESS
from helpers import login_user


@allure.feature("User login")
class TestLoginUser:
    @allure.title("Log in as an existing user")
    def test_login_existing_user(self, registered_user):
        credentials = {
            "email": registered_user["data"]["email"],
            "password": registered_user["data"]["password"],
        }
        response = login_user(credentials)
        response_body = response.json()

        assert {
            "status_code": response.status_code,
            "success": response_body.get("success"),
            "email": response_body.get("user", {}).get("email"),
            "has_access_token": bool(response_body.get("accessToken")),
            "has_refresh_token": bool(response_body.get("refreshToken")),
        } == {
            "status_code": 200,
            "success": SUCCESS,
            "email": credentials["email"],
            "has_access_token": True,
            "has_refresh_token": True,
        }

    @allure.title("Cannot log in with an incorrect email and password")
    def test_login_with_invalid_credentials(self, user_data):
        credentials = {
            "email": user_data["email"],
            "password": user_data["password"],
        }
        response = login_user(credentials)

        assert (response.status_code, response.json()) == (
            401,
            {
                "success": False,
                "message": INVALID_CREDENTIALS_MESSAGE,
            },
        )
