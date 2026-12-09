"""API minimale : recevoir un client et prédire son churn."""
import pickle

import numpy as np
import pandas as pd
from flask import Flask, jsonify, request

from train import FEATURES, ROOT

app = Flask(__name__)
with open(ROOT / 'model/churn.pkl', 'rb') as file:
    model = pickle.load(file)


@app.post('/predict')
def predict():
    client = request.get_json(silent=True)
    if not isinstance(client, dict) or any(name not in client for name in FEATURES):
        return jsonify(error='Envoyer un objet JSON avec les champs : ' + ', '.join(FEATURES)), 400
    try:
        X = pd.DataFrame([client], columns=FEATURES).astype(float)
        if not np.isfinite(X.to_numpy()).all():
            raise ValueError()
    except (ValueError, TypeError):
        return jsonify(error='Les champs doivent être des nombres finis.'), 400
    probability = float(model.predict_proba(X)[0, 1])
    return jsonify(churn=int(probability >= 0.5), probabilite_churn=probability)


if __name__ == '__main__':
    app.run(port=5000)
