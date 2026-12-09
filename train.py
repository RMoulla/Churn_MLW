"""Entraîner puis sauvegarder une régression logistique."""
import pickle
from pathlib import Path

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parent
FEATURES = ['Age', 'Total_Purchase', 'Account_Manager', 'Years', 'Num_Sites']

if __name__ == '__main__':
    data = pd.read_csv(ROOT / 'data/customer_churn.csv')
    X = data[FEATURES]
    y = data['Churn']
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(X_train, y_train)
    print(classification_report(y_test, model.predict(X_test), zero_division=0))

    (ROOT / 'model').mkdir(exist_ok=True)
    with open(ROOT / 'model/churn.pkl', 'wb') as file:
        pickle.dump(model, file)
    print('Modèle sauvegardé dans model/churn.pkl')
