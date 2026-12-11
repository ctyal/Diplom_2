from faker import Faker

fake = Faker('ru_RU')

class DataGeneration:
    @staticmethod
    def generate_user_payload():
        return {
            "email": fake.unique.email(),
            "password": fake.password(length=10, special_chars=False),
            "name": fake.first_name()
    }

class ErrorMessages:
    USER_ALREADY_EXISTS = "User already exists"                               #403 Forbldden
    REQUIRED_FIELDS_MISSING = "Email, password and name are required fields"  #403 Forbldden
    INCORRECT_CREDENTIALS = "email or password are incorrect"                 #401 Unauthorized
    NO_INGREDIENTS_PROVIDED = "Ingredient ids must be provided"               #400 Bad Request

class InvalidData:
    INVALID_HASH = "invalid_хэш_123"
    