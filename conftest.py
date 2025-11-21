import pytest
from utils.api_client import ApiClient
from utils.api_auth import AuthManager

@pytest.fixture
def client():
    return ApiClient()


@pytest.fixture(scope='session')
def token():
    auth = AuthManager()
    email = 'abc@xyz.com'
    password = 'pass123'
    phone = '9876543210'
    return auth.login(email,password,phone)


