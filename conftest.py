import pytest

from helpers import delete_user, generate_user_data, get_ingredients, register_user


@pytest.fixture
def user_data():
    return generate_user_data()


@pytest.fixture
def user_tokens_for_cleanup():
    tokens = []
    yield tokens

    for token in tokens:
        delete_user(token)


@pytest.fixture
def registered_user(user_data, user_tokens_for_cleanup):
    response = register_user(user_data)
    response.raise_for_status()

    response_body = response.json()
    user_tokens_for_cleanup.append(response_body["accessToken"])
    return {"data": user_data, "access_token": response_body["accessToken"]}


@pytest.fixture
def ingredient_hash():
    response = get_ingredients()
    response.raise_for_status()
    return response.json()["data"][0]["_id"]
