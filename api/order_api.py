import allure
from api.base_api import BaseApi
from data.urls import Endpoint

class OrderApi(BaseApi):
    @allure.step('Создание заказа')
    def create_order(self, payload, token=None):
        headers = None
        if token is not None:
            headers = {'Authorization': token}
        return self.post(Endpoint.CREATE_ORDER, json=payload, headers=headers)

    @allure.step('Получение данных ингредиентов')
    def get_ingredients(self):
        return self.get(Endpoint.GET_INGREDIENTS)