
import allure
import pytest
from data.helpers import ErrorMessages

@allure.epic('Учебный сервис Stellar Burgers')
@allure.feature('Пользователи')
@allure.story('Создание Пользователя')
class TestCreateUser:
    @allure.title('Позитивный сценарий: создание пользователя')
    @allure.description('Проверка создания пользователя со всеми заполненными обязательными полями')
    @pytest.mark.positive
    def test_create_new_user_success(self, user_api, generate_new_user):
        with allure.step('Отправка запроса на создание пользователя'):
            response = user_api.create_user(generate_new_user)
        with allure.step('Проверка ответа'):
            assert response.status_code == 200, \
                f'Ожидался статус 200, получен {response.status_code}. Тело {response.text}'
            assert response.json().get('success') is True

    @allure.title('Негативный сценарий: создание дубликата пользователя')
    @allure.description('Проверка ошибки 403 при создании пользователя, который уже зарегистрирован')
    @pytest.mark.negative
    def test_create_duplicate_user_fail(self, user_api, create_new_user):
        payload, _ = create_new_user
        with allure.step('Повторно создаём пользователя'):
            response = user_api.create_user(payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 403, \
                f'Ожидался статус 403, получен {response.status_code}. Тело {response.text}'
            assert ErrorMessages.USER_ALREADY_EXISTS in response.text,\
                f'Ожидалась ошибка {ErrorMessages.USER_ALREADY_EXISTS}, получено {response.text}'


    @allure.title('Негативный сценарий: создание пользователя с отсутствующим полем')
    @allure.description('Проверка ошибки 403 при создании пользователя при отсутствующих обязательных полях: email, password, name')
    @pytest.mark.negative
    @pytest.mark.parametrize(
        'missing_field',
        [
            ['email'],
            ['password'],
            ['name'],
            ['email', 'password', 'name']
        ],
        ids=[
            'Нет поля email',
            'Нет поля password',
            'Нет поля name',
            'Нет всех полей'
        ]
    )
    def test_create_new_user_with_missing_field_fail(self, user_api, generate_new_user, missing_field):
        payload = generate_new_user.copy()
        for field in missing_field:
            del payload[field]
        with allure.step('Отправка запроса на создание пользователя с отсутствующим полем'):
            response = user_api.create_user(payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 403, \
                f'Ожидался статус 403, получен {response.status_code}. Тело {response.text}'
            assert ErrorMessages.REQUIRED_FIELDS_MISSING in response.text, \
                f'Ожидалась ошибка {ErrorMessages.REQUIRED_FIELDS_MISSING}, получено {response.text}'

    @allure.title('Негативный сценарий: создание пользователя с пустым полем')
    @allure.description('Проверка ошибки 403 при создании пользователя при передаче пустой строки в обязательных полях: email, password, name')
    @pytest.mark.negative
    @pytest.mark.parametrize(
        'empty_field', 
        [
            ['email'], 
            ['password'], 
            ['name'],
            ['email', 'password', 'name']
        ], 
        ids=[
            'Пустое поле email',
            'Пустое поле password',
            'Пустое поле name',
            'Все поля пустые'
        ]
    )
    def test_create_user_with_empty_field_fail(self, user_api, generate_new_user, empty_field):
        payload = generate_new_user
        for field in empty_field:
            payload[field] = ''
        with allure.step(f'Отправка запроса с пустым полем {empty_field}'):
            response = user_api.create_user(payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 403, \
                f'Ожидался статус 403, получен {response.status_code}. Тело {response.text}'
            assert ErrorMessages.REQUIRED_FIELDS_MISSING in response.text, \
                f'Ожидалась ошибка {ErrorMessages.REQUIRED_FIELDS_MISSING}, получено {response.text}'

@allure.epic('Учебный сервис Stellar Burgers')
@allure.feature('Пользователи')
@allure.story('Авторизация Пользователя')
class TestLoginUser:
    @allure.title('Позитивный сценарий: авторизация пользователя')
    @allure.description('Проверка авторизации существующего пользователя')
    @pytest.mark.positive    
    def test_login_user_success(self, user_api, create_new_user):
        user_data, _ = create_new_user
        payload = {
            'email': user_data['email'],
            'password': user_data['password']
        }
        with allure.step('Отправка запроса на авторизацию'):
            response = user_api.login_user(payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 200, \
                f'Ожидался статус 200, получен {response.status_code}. Тело {response.text}'
            assert response.json().get('success') is True

    @allure.title('Негативный сценарий: авторизация с неверными или пустыми данными')
    @allure.description('Проверка ошибки 401 при авторизации при вводе неверных или пустых логина и пароля')
    @pytest.mark.negative
    @pytest.mark.parametrize(
        'field',
        [
            'non_existent_user',
            'invalid_login',
            'invalid_password',
            'empty_login',
            'empty_password',
            'both_empty'
        ],
        ids=[
            'Несуществующий пользователь (оба поля неверные)',
            'Неверный логин',
            'Неверный пароль',
            'Пустой логин',
            'Пустой пароль',
            'Оба поля пустые'
        ]
    )
    def test_login_user_invalid_credentials_fail(self, user_api, create_new_user, field):
        user_data, _ = create_new_user
        payload = {
            'email': user_data['email'],
            'password': user_data['password']
        }

        if field == 'non_existent_user':
            payload['email'] = f"invalid_{payload['email']}"
            payload['password'] = f"invalid_{payload['password']}"
        elif field == 'invalid_login':
            payload['email'] = f"invalid_{payload['email']}"
        elif field == 'invalid_password':
            payload['password'] = f"invalid_{payload['password']}"
        elif field == 'empty_login':
            payload['email'] = ''
        elif field == 'empty_password':
            payload['password'] = ''
        elif field == 'both_empty':
            payload['email'] = ''
            payload['password'] = ''

        with allure.step('Отправка запроса на авторизацию с некорректными данными'):
            response = user_api.login_user(payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 401, \
                f'Ожидался статус 401, получен {response.status_code}. Тело {response.text}'
            assert ErrorMessages.INCORRECT_CREDENTIALS in response.text, \
                f'Ожидалась ошибка {ErrorMessages.INCORRECT_CREDENTIALS}, получено {response.text}'

    @allure.title('Негативный сценарий: авторизация пользователя с отсутствующими полями')
    @allure.description('Проверка ошибки 401 при авторизации пользователя при отсутствии одного или обоих обязательных полей')
    @pytest.mark.negative
    @pytest.mark.parametrize(
        'missing_fields',
        [
            ['email'],
            ['password'],
            ['email', 'password']
        ],
        ids=[
            'Нет поля email',
            'Нет поля password',
            'Нет обоих полей (email и password)'
        ]
    )
    def test_login_user_with_missing_fields_fail(self, user_api, create_new_user, missing_fields):
        user_data, _ = create_new_user
        payload = {
            'email': user_data['email'],
            'password': user_data['password']
        }
        for field in missing_fields:
            del payload[field]

        with allure.step('Отправка запроса на авторизацию с отсутствующим полем'):
            response = user_api.login_user(payload)
        with allure.step('Проверка ответа'):
            assert response.status_code == 401, \
                f'Ожидался статус 401, получен {response.status_code}. Тело {response.text}'
            assert ErrorMessages.INCORRECT_CREDENTIALS in response.text, \
                f'Ожидалась ошибка {ErrorMessages.INCORRECT_CREDENTIALS}, получено {response.text}'
