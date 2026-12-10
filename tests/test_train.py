import joblib
import train  # Exécute l'entraînement et sauvegarde le modèle


def test_model_is_trained():
    # Le modèle a appris un coefficient pour chacune des quatre variables
    assert train.model[-1].coef_.shape == (1, 4)


def test_saved_model_predicts():
    model = joblib.load('model/churn.pkl')
    prediction = model.predict([[42, 0, 7.22, 8]])
    assert prediction[0] == 0
