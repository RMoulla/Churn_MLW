from pathlib import Path
import runpy
import shutil

import joblib
import pandas as pd
import pytest
from sklearn.linear_model import LogisticRegression


@pytest.fixture
def trained_model_path(tmp_path, monkeypatch):
    # Entraîner dans un dossier temporaire pour préserver le modèle du projet
    project = Path(__file__).resolve().parents[1]
    shutil.copytree(project / 'data', tmp_path / 'data')
    (tmp_path / 'model').mkdir()
    monkeypatch.chdir(tmp_path)
    runpy.run_path(str(project / 'train.py'))
    return tmp_path / 'model' / 'churn.pkl'


def test_train_saves_model(trained_model_path):
    assert trained_model_path.is_file()
    model = joblib.load(trained_model_path)
    assert isinstance(model, LogisticRegression)
    assert model.coef_.shape == (1, 4)


def test_trained_model_predicts(trained_model_path):
    model = joblib.load(trained_model_path)
    clients = pd.DataFrame(
        [[42, 0, 7.22, 8], [42, 0, 7.22, 15]],
        columns=['Age', 'Account_Manager', 'Years', 'Num_Sites']
    )
    assert model.predict(clients).tolist() == [0, 1]
