from helpers import generate_random_string


DRIVER_NAME = None
SAMPLE_EMAIL = "test@test.test"

def generate_user_data():
    return {
        "email": f'{generate_random_string(8)}@mail.ru',
        "password": 'P@ssw0rd',
        "name": generate_random_string(8)
    }

