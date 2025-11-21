import requests
import pytest

def test_demo1_1(client, token):   
    heads = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }
    response = client.get('/posts/3', headers = heads)
    assert response.status_code == 200
    print(f'\nBody: {response.json()}')
    print(f'\nHeaders: {response.headers}')
    # extracting desired data from the json.
    data = response.json()  # Convert JSON to Python dict
    print(f'\nTitle: {data['title']}')
    print(f'\nUser ID: {data['userId']}')

def test_demo1_2(client, token):
    params = {'postId' : 99}
    heads = {'Authorization': f'Bearer {token}'}
    try:
        resp = client.get('/comments', params=params, headers = heads)
        dataa = resp.json()
        assert dataa[2]['email'] == 'Gilda@jacques.org'
    except requests.exceptions.Timeout:
        pytest.fail('API Timed Out')

# there are 5 items with postid as 99, 'dataa' contains all those 5 items in a list of dictionaries, so to access an item's data, we need to use that item's index value,
# in this case, data[2][email] -> we are checking(asserting) whether the info called 'email' in the 2nd index of the 'dataa' dictionary is equal to that email id.




