from app import app


def test_home():
    response = app.test_client().get('/')
    assert response.status_code == 200
    assert b'<form' in response.data


def test_predict():
    response = app.test_client().post('/predict', data={
        'Age': 42,
        'Account_Manager': 0,
        'Years': 7.22,
        'Num_Sites': 8
    })
    assert response.status_code == 200
    assert response.get_json() == {'churn_prediction': 0}
