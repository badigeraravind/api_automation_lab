import pytest
from utils.schema_validator import validate_schema
   
@pytest.mark.parametrize('id',[1,8,-7,17,5])
def test_multiple_ids(id, client, token):
    heads = {'Authorization': f'Bearer: {token}'}
    response = client.get(f'/users/{id}', headers = heads)
    if response.status_code != 200:
        print(f'\nID: {id}: NOT FOUND\n')
        pytest.skip()
    data = response.json()
    print(f'\nID: {id}\nName: {data['name']}\nWebsite: {data['website']}')    
    #accessing nested value in the json -> in below case, latitude info is present inside address > geo > lat
    print(f'Latitude: {data['address']['geo']['lat']}')
    print(f'Longitude: {data['address']['geo']['lng']}')


def test_check_schema(client, token):
    print('\n== schema validation flow ==')
    heads = {'Authorization': f'Bearer: {token}'}
    respo = client.get('/photos', headers = heads)
    exp_schema = [
        {
            'albumId' : int,
            'id' : int,
            'title' : str,
            'url' : str,
            'thumbnailUrl' : str
        }
    ]
    validate_schema(respo.json(), exp_schema)
