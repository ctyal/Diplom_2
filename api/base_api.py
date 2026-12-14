import requests
import allure
from data.urls import Url

class BaseApi:
    def __init__(self):
        self.base_url = Url.BASE_URL

    @allure.step("Выполнение POST запроса")
    def post(self, endpoint, data=None, json=None, params=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        return requests.post(url, data=data, json=json, params=params, headers=headers)

    @allure.step("Выполнение GET запроса")
    def get(self, endpoint, params=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        return requests.get(url, params=params, headers=headers)

    @allure.step("Выполнение DELETE запроса")
    def delete(self, endpoint, params=None, headers=None):
        url = f"{self.base_url}{endpoint}"
        return requests.delete(url, params=params, headers=headers)
