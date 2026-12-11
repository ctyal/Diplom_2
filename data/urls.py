class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru'

class Endpoint:
    CREATE_USER = '/api/auth/register'   #POST
    DELETE_USER = '/api/auth/user'       #DELETE
    LOGIN_USER = '/api/auth/login'       #POST
    CREATE_ORDER = '/api/orders'         #POST
    GET_INGREDIENTS = '/api/ingredients' #GET
