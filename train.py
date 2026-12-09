import pandas as pd
import pickle
from sklearn.linear_model import LogisticRegression

# 1. Lire les données
data = pd.read_csv('data/customer_churn.csv')

# 2. Séparer les informations clients et la cible à prédire
X = data[['Age', 'Total_Purchase', 'Account_Manager', 'Years', 'Num_Sites']]
y = data['Churn']

# 3. Entraîner une régression logistique
model = LogisticRegression(max_iter=10000)
model.fit(X, y)

# 4. Sauvegarder le modèle
with open('model/churn.pkl', 'wb') as fichier:
    pickle.dump(model, fichier)

print('Modèle sauvegardé dans model/churn.pkl')
