import pytest
import requests

from helpers import generate_user_data
from urls import INGREDIENTS_URL, REGISTER_USER_URL, USER_URL


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def user_tokens_for_cleanup():
    tokens = []
    yield tokens

    for token in tokens:
        requests.delete(USER_URL, headers={"Authorization": token}, timeout=10)


@pytest.fixture
def registered_user(user_data, user_tokens_for_cleanup):
    response = requests.post(REGISTER_USER_URL, json=user_data, timeout=10)
    assert response.status_code == 200, "Failed to create a user for the test"

    response_body = response.json()
    user_tokens_for_cleanup.append(response_body["accessToken"])
    return {"data": user_data, "access_token": response_body["accessToken"]}


@pytest.fixture
def ingredient_hash():
    response = requests.get(INGREDIENTS_URL, timeout=10)
    assert response.status_code == 200, "Failed to get ingredients for the test"
    return response.json()["data"][0]["_id"]
