import allure

from data import INGREDIENTS_REQUIRED_MESSAGE, INVALID_INGREDIENT_HASH, SUCCESS
from helpers import create_order


@allure.feature("Order creation")
class TestCreateOrder:
    @allure.title("Create an order with authorization and ingredients")
    def test_create_order_with_authorization(self, registered_user, ingredient_hash):
        response = create_order(
            [ingredient_hash], access_token=registered_user["access_token"]
        )
        response_body = response.json()

        assert {
            "status_code": response.status_code,
            "success": response_body.get("success"),
            "has_order_number": bool(response_body.get("order", {}).get("number")),
        } == {
            "status_code": 200,
            "success": SUCCESS,
            "has_order_number": True,
        }

    @allure.title("Create an order without authorization")
    def test_create_order_without_authorization(self, ingredient_hash):
        response = create_order([ingredient_hash])
        response_body = response.json()

        assert {
            "status_code": response.status_code,
            "success": response_body.get("success"),
            "has_order_number": bool(response_body.get("order", {}).get("number")),
        } == {
            "status_code": 200,
            "success": SUCCESS,
            "has_order_number": True,
        }

    @allure.title("Cannot create an order without ingredients")
    def test_create_order_without_ingredients(self):
        response = create_order([])

        assert (response.status_code, response.json()) == (
            400,
            {
                "success": False,
                "message": INGREDIENTS_REQUIRED_MESSAGE,
            },
        )

    @allure.title("Cannot create an order with an invalid ingredient hash")
    def test_create_order_with_invalid_ingredient_hash(self):
        response = create_order([INVALID_INGREDIENT_HASH])

        assert response.status_code == 500
