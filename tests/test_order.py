import allure
import pytest
from data.helpers import ErrorMessages, InvalidData


@allure.epic('Учебный сервис Stellar Burgers')
@allure.feature('Заказы')
@allure.story('Создание заказа')
class TestCreateOrder:
    @allure.title('Позитивный сценарий: создание заказа с авторизацией и ингредиентами')
    @allure.description('Проверка успешного создания заказа авторизованным пользователем с валидными ингредиентами')
    @pytest.mark.positive
    def test_create_order_auth_with_ingredients_success(self, order_api, create_new_user, ingredients):
        _, token = create_new_user
        payload = {'ingredients': ingredients}
        with allure.step('Отправка запроса на создание заказа с авторизацией'):
            response = order_api.create_order(payload, token=token)
        with allure.step('Проверка ответа'):
            assert response.status_code == 200, \
                f'Ожидался статус 200, получен {response.status_code}. Тело {response.text}'
            assert response.json().get('success') is True
            assert 'number' in response.json().get('order', {})

    @allure.title('Позитивный сценарий: создание заказа без авторизации с ингредиентами')
    @allure.description('Проверка создания заказа неавторизованным пользователем с валидными ингредиентами')
    @pytest.mark.positive
    def test_create_order_unauth_with_ingredients_success(self, order_api, ingredients):
        payload = {'ingredients': ingredients}
        with allure.step('Отправка запроса на создание заказа без авторизации'):
            response = order_api.create_order(payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 200, \
                f'Ожидался статус 200, получен {response.status_code}. Тело {response.text}'
            assert response.json().get('success') is True
            assert 'number' in response.json().get('order', {})

    @allure.title('Негативный сценарий: создание заказа без ингредиентов (с авторизацией и без)')
    @allure.description('Проверка ошибки 400 при создании заказа с пустым списком ингредиентов')
    @pytest.mark.negative
    @pytest.mark.parametrize(
        'with_auth', 
        [True, False], 
        ids=['С авторизацией', 'Без авторизации']
    )
    def test_create_order_no_ingredients_fail(self, order_api, create_new_user, with_auth):
        if with_auth:
            _, token = create_new_user
        else:
            token = None
        payload = {'ingredients': []}
        with allure.step('Отправка запроса на создание заказа без ингредиентов'):
            response = order_api.create_order(payload, token=token)
        with allure.step('Проверка ответа'):
            assert response.status_code == 400, \
                f'Ожидался статус 400, получен {response.status_code}. Тело {response.text}'
            assert ErrorMessages.NO_INGREDIENTS_PROVIDED in response.text, \
                f'Ожидалась ошибка {ErrorMessages.NO_INGREDIENTS_PROVIDED}, получено {response.text}'

    @allure.title('Негативный сценарий: создание заказа с неверным хешем ингредиентов (с авторизацией и без)')
    @allure.description('Проверка ошибки 500 при передаче несуществующего хеша ингредиента')
    @pytest.mark.negative
    @pytest.mark.parametrize(
        'with_auth',
        [True, False],
        ids=['С авторизацией', 'Без авторизации']
    )
    def test_create_order_invalid_ingredient_fail(self, order_api, create_new_user, with_auth):
        if with_auth:
            _, token = create_new_user
        else:
            token = None
        payload = {'ingredients': [InvalidData.INVALID_HASH]}
        with allure.step('Отправка запроса на создание заказа с неверным хешем ингредиента'):
            response = order_api.create_order(payload, token=token)
        with allure.step('Проверка ответа'):
            assert response.status_code == 500, \
                f'Ожидался статус 500, получен {response.status_code}. Тело {response.text}'
            