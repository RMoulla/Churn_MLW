# TP débutant MLOps : du modèle à une API

Objectif : entraîner une régression logistique, sauvegarder le modèle, puis l'utiliser avec Flask.

## Les fichiers

- `data/customer_churn.csv` : les données complètes (900 clients).
- `train.py` : entraîne le modèle et le sauvegarde.
- `model/churn.pkl` : le modèle déjà entraîné.
- `app.py` : charge le modèle et renvoie une prédiction.

`Churn = 1` signifie que le client part ; `Churn = 0` signifie qu'il reste.

## 1. Installer les bibliothèques

Avec Python 3.10 ou 3.11, ouvrir un terminal dans le dossier du projet. Toutes les commandes suivantes s'exécutent depuis ce dossier.

```bash
pip install -r requirements.txt
```

## 2. Entraîner le modèle

Lire les quatre étapes de `train.py`, puis lancer :

```bash
python train.py
```

Le modèle apprend à partir de cinq colonnes numériques. `max_iter=10000` laisse au calcul suffisamment d'itérations pour converger. Le fichier `model/churn.pkl` est créé ou remplacé.

Pour ce premier TP, on utilise toutes les données pour l'entraînement. On ne mesure donc pas la performance sur de nouveaux clients. La séparation entraînement/test sera une étape ultérieure.

## 3. Démarrer Flask

Lire `app.py`, puis lancer :

```bash
python app.py
```

Flask charge le modèle et attend une requête sur `http://127.0.0.1:5000/predict`. Garder ce terminal ouvert.

## 4. Envoyer un client

Dans un second terminal :

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H 'Content-Type: application/json' \
  -d '{"Age":42,"Total_Purchase":11066.8,"Account_Manager":0,"Years":7.22,"Num_Sites":8}'
```

La réponse est un JSON : `{"churn":0}` ou `{"churn":1}`.

Le code suppose que la requête contient les cinq champs numériques de l'exemple. Il est volontairement limité à un exercice local. Arrêter Flask avec Ctrl+C et le redémarrer après un nouvel entraînement. Charger uniquement le fichier pickle fourni ou créé par votre script.

## À faire

1. Exécuter l'entraînement et repérer le fichier `.pkl`.
2. Démarrer Flask et envoyer la requête d'exemple.
3. Modifier `Years` et `Num_Sites`, puis renvoyer la requête.
4. Expliquer le rôle de `train.py`, du fichier `.pkl` et de `app.py`.
