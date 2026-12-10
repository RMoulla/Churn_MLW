import pytest
from app import app


def test_home():
    response = app.test_client().get('/')
    assert response.status_code == 200
    assert b'<form' in response.data


# Deux profils connus permettent de vérifier les deux résultats possibles
@pytest.mark.parametrize('num_sites, expected', [(8, 0), (15, 1)])
def test_predict(num_sites, expected):
    response = app.test_client().post('/predict', data={
        'Age': 42,
        'Account_Manager': 0,
        'Years': 7.22,
        'Num_Sites': num_sites
    })
    assert response.status_code == 200
    assert response.get_json() == {'churn_prediction': expected}
