import os

TIMEOUT = 5
ENVIRONMENTS = {
    "dev": "https://dev.api.yourgame.com",
    "qa": "https://jsonplaceholder.typicode.com",
    "staging": "https://staging.api.yourgame.com",
    "prod": "https://api.yourgame.com"
}
DEFAULT_ENV = 'qa'

def get_active_env() -> str:
    return os.getenv('TEST_ENV',DEFAULT_ENV).lower()

def get_env_url() -> str:
    env = get_active_env()
    base = ENVIRONMENTS.get(env)   #get the url of the test env
    if not base:
        base = ENVIRONMENTS[DEFAULT_ENV]
    return base

#============================================================================================================
CREDENTIALS = {
    "dev": {"email": "dev_user@test.com", "password": "dev_pass", "code":"dev@123"},
    "qa": {"email": "qa_user@test.com", "password": "qa_pass", "code":"qa@123"},
    "staging": {"email": "staging_user@test.com", "password": "staging_pass", "code":"staging@123"},
    "prod": {"email": "prod_user@test.com", "password": "prod_pass", "code":"prod@123"}
}

def get_credentials():
    env = get_active_env()
    cred = CREDENTIALS.get(env, CREDENTIALS[DEFAULT_ENV])
    return cred
