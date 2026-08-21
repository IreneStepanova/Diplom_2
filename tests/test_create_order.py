import allure
import requests

from data import INGREDIENTS_REQUIRED_MESSAGE, INVALID_INGREDIENT_HASH, SUCCESS
from helpers import attach_response
from urls import ORDERS_URL


@allure.feature("Order creation")
class TestCreateOrder:
    @allure.title("Create an order with authorization and ingredients")
    def test_create_order_with_authorization(self, registered_user, ingredient_hash):
        with allure.step("Create an authorized order"):
            response = requests.post(
                ORDERS_URL,
                json={"ingredients": [ingredient_hash]},
                headers={"Authorization": registered_user["access_token"]},
                timeout=10,
            )
            attach_response(response)

        with allure.step("Check the created order"):
            response_body = response.json()
            assert response.status_code == 200
            assert response_body["success"] is SUCCESS
            assert response_body["order"]["number"]

    @allure.title("Create an order without authorization")
    def test_create_order_without_authorization(self, ingredient_hash):
        with allure.step("Create an unauthorized order with ingredients"):
            response = requests.post(
                ORDERS_URL, json={"ingredients": [ingredient_hash]}, timeout=10
            )
            attach_response(response)

        with allure.step("Check the created order"):
            response_body = response.json()
            assert response.status_code == 200
            assert response_body["success"] is SUCCESS
            assert response_body["order"]["number"]

    @allure.title("Cannot create an order without ingredients")
    def test_create_order_without_ingredients(self):
        with allure.step("Create an order with an empty ingredient list"):
            response = requests.post(
                ORDERS_URL, json={"ingredients": []}, timeout=10
            )
            attach_response(response)

        with allure.step("Check the missing ingredients error"):
            assert response.status_code == 400
            assert response.json() == {
                "success": False,
                "message": INGREDIENTS_REQUIRED_MESSAGE,
            }

    @allure.title("Cannot create an order with an invalid ingredient hash")
    def test_create_order_with_invalid_ingredient_hash(self):
        with allure.step("Create an order with an invalid ingredient hash"):
            response = requests.post(
                ORDERS_URL,
                json={"ingredients": [INVALID_INGREDIENT_HASH]},
                timeout=10,
            )
            attach_response(response)

        with allure.step("Check the server error"):
            assert response.status_code == 500
