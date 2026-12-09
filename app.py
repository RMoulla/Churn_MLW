import pickle
import pandas as pd
from flask import Flask, request, jsonify

# 1. Charger le modèle entraîné
with open('model/churn.pkl', 'rb') as fichier:
    model = pickle.load(fichier)

app = Flask(__name__)

# 2. Recevoir un client et renvoyer sa prédiction
@app.route('/predict', methods=['POST'])
def predict():
    client = request.get_json()
    X = pd.DataFrame([client])
    X = X[['Age', 'Total_Purchase', 'Account_Manager', 'Years', 'Num_Sites']]
    prediction = model.predict(X)
    return jsonify({'churn': int(prediction[0])})

# 3. Démarrer le serveur local
app.run(port=5000)
