import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression     
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

# 1. Lire les données
data = pd.read_csv('data/customer_churn.csv')  

# 2. Séparer les informations clients et la cible à prédire
X = data[['Age', 'Account_Manager', 'Years', 'Num_Sites']]
y = data['Churn']   

# 3. Standardiser les données puis entraîner une régression logistique
model = make_pipeline(StandardScaler(), LogisticRegression())
model.fit(X, y)

# 4. Sauvegarder le scaler et le modèle ensemble
joblib.dump(model, 'model/churn.pkl')

print('Modèle sauvegardé dans model/churn.pkl')
