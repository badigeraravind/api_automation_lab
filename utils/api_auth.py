import requests
from config import get_env_url, TIMEOUT

class AuthManager:

    def login(self, email, password, phone):
        env_url = get_env_url()
        base_url = f'{env_url}/users'
        payload = {
            'email': email,
            'password': password,
            'phone': phone
        }
        response = requests.post(base_url, json=payload, timeout=TIMEOUT)
        if response.status_code != 201:
            raise Exception (f'Login failed with status code: {response.status_code}')
        data = response.json()
        token = data.get('phone')       #assuimg phone number as token for test purpose
        if not token:
            raise Exception (f'Token not found in the login response')
        return token
    


