import random
import string
import requests
from urls import Urls

class UserRandomData:

    @staticmethod
    def create_user_data():
        email = UserRandomData.user_email()
        password = ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation, k = random.choice(range(7, 25))))
        name = UserRandomData.user_name()
        payload = {
            "email": email,
            "password": password,
            "name": name
        }
        return payload
    
    @staticmethod
    def user_email():
        domain = 'qa.com'
        prefix = ''.join(random.choices(string.ascii_letters + string.digits, k = random.choice(range(15, 25))))
        return f'{prefix}@{domain}'
    
    @staticmethod
    def user_name():
        return ''.join(random.choices(string.ascii_letters, k = random.choice(range(5, 15))))
    
class UserMethods:

    @staticmethod
    def user_create(payload):
        email = payload["email"]
        password = payload["password"]
        requests.post(Urls.USER_CREATE, json=payload)
        return email, password
    
    @staticmethod
    def user_login(payload):
        response = requests.post(Urls.USER_LOGIN, json=payload)
        status_code = response.status_code
        formated_response = response.json()
        return status_code, formated_response

    @staticmethod
    def user_delete(bearer_token):
        headers = {
            "Authorization": bearer_token
            }
        response = requests.delete(Urls.USER, headers=headers)
        status_code = response.status_code
        formated_response = response.json()
        return status_code, formated_response
    