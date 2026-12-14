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
  