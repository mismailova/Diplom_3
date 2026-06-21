import requests
import data
import urls

def create_user():
    user_data = data.generate_user_data()
    requests.post(urls.REGISTER_URL_FOR_API, json=user_data)
    return user_data
