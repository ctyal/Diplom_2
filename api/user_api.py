import allure
from api.base_api import BaseApi
from data.urls import Endpoint

class UserApi(BaseApi):
    @allure.step('Регистрация нового пользователя')
    def create_user(self, payload):
        return self.post(Endpoint.CREATE_USER, json=payload)

    @allure.step('Авторизация пользователя')
    def login_user(self, payload):
        return self.post(Endpoint.LOGIN_USER, json=payload)

    @allure.step('Удаление пользователя')
    def delete_user(self, token):
        headers = {'Authorization': token}
        return self.delete(Endpoint.DELETE_USER, headers=headers)