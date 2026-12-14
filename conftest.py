import pytest
from api.user_api import UserApi
from api.order_api import OrderApi
from data.helpers import DataGeneration

@pytest.fixture
def user_api():
    return UserApi()

@pytest.fixture
def order_api():
    return OrderApi()

@pytest.fixture
def generate_new_user(user_api):
    payload = DataGeneration.generate_user_payload()
    yield payload
    login_response = user_api.login_user({
        "email": payload["email"],
        "password": payload["password"]
    })
    token = login_response.json().get("accessToken")
    if token:
        user_api.delete_user(token)

@pytest.fixture
def create_new_user(user_api):
    payload = DataGeneration.generate_user_payload()
    response = user_api.create_user(payload)
    token = response.json().get("accessToken")
    yield payload, token
    if token:
        user_api.delete_user(token)

@pytest.fixture
def ingredients(order_api):
    response = order_api.get_ingredients()
    items = response.json().get("data", [])
    return [items[0]["_id"], items[1]["_id"]]

@pytest.fixture
def auth_token(with_auth, create_new_user):
    if with_auth:
        _, token = create_new_user
        return token
    return None
