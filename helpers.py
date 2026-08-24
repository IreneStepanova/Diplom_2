from uuid import uuid4

import allure
import requests

from urls import (
    INGREDIENTS_URL,
    LOGIN_USER_URL,
    ORDERS_URL,
    REGISTER_USER_URL,
    USER_URL,
)


def generate_user_data():
    unique_id = uuid4().hex
    return {
        "email": f"test_{unique_id}@example.com",
        "password": f"Password_{unique_id}",
        "name": f"User_{unique_id}",
    }


def attach_response(response):
    allure.attach(
        response.text,
        name=f"Response {response.status_code}",
        attachment_type=allure.attachment_type.JSON,
    )


@allure.step("Register user: POST /api/auth/register")
def register_user(user_data):
    response = requests.post(REGISTER_USER_URL, json=user_data, timeout=10)
    attach_response(response)
    return response


@allure.step("Log in user: POST /api/auth/login")
def login_user(credentials):
    response = requests.post(LOGIN_USER_URL, json=credentials, timeout=10)
    attach_response(response)
    return response


@allure.step("Delete user: DELETE /api/auth/user")
def delete_user(access_token):
    response = requests.delete(
        USER_URL, headers={"Authorization": access_token}, timeout=10
    )
    attach_response(response)
    return response


@allure.step("Get ingredients: GET /api/ingredients")
def get_ingredients():
    response = requests.get(INGREDIENTS_URL, timeout=10)
    attach_response(response)
    return response


@allure.step("Create order: POST /api/orders")
def create_order(ingredients, access_token=None):
    headers = {"Authorization": access_token} if access_token else None
    response = requests.post(
        ORDERS_URL,
        json={"ingredients": ingredients},
        headers=headers,
        timeout=10,
    )
    attach_response(response)
    return response
