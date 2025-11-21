import requests
import pytest

def test_demo2(client, token):
    payload = {
        'email' : 'a@b.com',
        'password' : 'pass',
    }
    heads = {'Authorization':f'Bearer {token}'}
    try:
        response = client.post('/users', json = payload, headers = heads)
        assert response.elapsed.total_seconds() < 0.7    #checking the performance of the api, assert fails if api takes more than 700ms.
        assert response.status_code == 201 , f'Add User Failed: {response.status_code} {response.text}'
        assert response.json()['id'] == 11
        data = response.json()
        assert 'password' in data
        assert data['email'] == 'a@b.com'
    except requests.exceptions.Timeout:
        pytest.fail('API Timed Out')
    except ValueError:
        raise AssertionError("Invalid JSON response")