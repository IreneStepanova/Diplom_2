from uuid import uuid4

import allure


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
