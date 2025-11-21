import requests
from config import get_env_url, TIMEOUT

class ApiClient:

    def get(self, endpoint, headers = None, params = None):
        env_url = get_env_url()
        base_url = f'{env_url}{endpoint}'
        return requests.get(base_url, headers=headers, params=params, timeout=TIMEOUT)
    
    def post(self, endpoint, headers = None, params = None, json = None):
        env_url = get_env_url()
        base_url = f'{env_url}{endpoint}'
        return requests.post(base_url, headers = headers, params = params, timeout = TIMEOUT, json = json)
    
    def put(self, endpoint, headers = None, params = None, json = None):
        env_url = get_env_url()
        base_url = f'{env_url}{endpoint}'
        return requests.put(base_url, headers = headers, params = params, timeout = TIMEOUT, json = json)
    
    def patch(self, endpoint, headers = None, params = None, json = None):
        env_url = get_env_url()
        base_url = f'{env_url}{endpoint}'
        return requests.patch(base_url, headers = headers, params = params, timeout = TIMEOUT, json = json)
    
    def delete(self, endpoint, headers = None, params = None):
        env_url = get_env_url()
        base_url = f'{env_url}{endpoint}'
        return requests.delete(base_url, headers = headers, params = params, timeout = TIMEOUT)

    

