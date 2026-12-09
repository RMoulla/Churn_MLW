# TP — Prédire le churn avec une régression logistique et Flask

Objectif : entraîner un modèle, le sauvegarder au format pickle, puis l'utiliser dans une API Flask. Durée indicative : 45 à 60 minutes.

Dépôt : https://github.com/RMoulla/Churn_MLW. Le fichier `data/customer_churn.csv` contient 900 clients. Ici, `data/` et `model/` sont deux dossiers du même dépôt.

## 1. Installer les dépendances

Avec Python 3.10 ou 3.11, ouvrir un terminal dans ce dossier :

```bash
python -m venv .venv
source .venv/bin/activate
# Sous Windows : .venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Observer les données

Ouvrir `data/customer_churn.csv`. La cible `Churn` vaut 1 pour un départ et 0 sinon.

Nous utilisons uniquement cinq variables numériques : `Age`, `Total_Purchase`, `Account_Manager`, `Years`, `Num_Sites`. Le CSV complet est fourni. Le modèle utilise seulement les cinq variables numériques ; les noms, adresses, entreprises et dates ne sont pas utilisés pour la prédiction.

Questions : combien de clients ont quitté le service ? Le jeu est-il équilibré ? Pourquoi ne pas utiliser `Churn` comme variable d'entrée ?

## 3. Entraîner et sauvegarder

Lire puis exécuter `train.py` :

```bash
python train.py
```

Le script réserve 20 % des données pour le test, avec la même proportion de départs. Il entraîne une pipeline `StandardScaler` + `LogisticRegression` uniquement sur les données d'entraînement, affiche les métriques et sauvegarde la pipeline complète dans `model/churn.pkl`.

Le modèle entraîné est déjà fourni. Relancer le script le remplace. La standardisation est incluse dans le fichier : l'API peut recevoir les valeurs brutes. Charger uniquement un pickle de confiance et conserver les versions des bibliothèques utilisées pour l'entraînement.

Résultats obtenus avec `random_state=42` : exactitude 91 %, précision sur les départs 81 %, rappel sur les départs 57 %, F1 sur les départs 67 %. Le test contient 150 clients sans départ et 30 avec départ. Ces résultats illustrent un TP, pas une validation métier.

Questions : pourquoi une exactitude élevée ne suffit-elle pas ? Que mesure le rappel de la classe 1 ? Pourquoi entraîner le scaler uniquement sur le jeu d'entraînement ?

## 4. Lancer l'API

```bash
python app.py
```

Le serveur local écoute sur `http://127.0.0.1:5000`. Il charge le modèle au démarrage. Après un nouvel entraînement, redémarrer Flask.

Dans un second terminal :

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H 'Content-Type: application/json' \
  -d '{"Age":42,"Total_Purchase":11066.8,"Account_Manager":0,"Years":7.22,"Num_Sites":8}'
```

Sous PowerShell, utiliser `curl.exe` ou `Invoke-RestMethod`.

La réponse JSON contient `churn` (0 ou 1) et `probabilite_churn` (entre 0 et 1). Le seuil de décision est 0,5. Les cinq champs sont obligatoires et numériques ; une entrée incorrecte renvoie HTTP 400. La route accepte un seul client à la fois. Le serveur Flask intégré est destiné à ce TP local.

## 5. Expérimenter

1. Modifier `Years` et `Num_Sites` dans la requête et observer la probabilité.
2. Retirer un champ et constater la réponse 400.
3. Modifier le seuil à 0,3 dans `app.py`, redémarrer et comparer la décision.
4. Expliquer pourquoi changer le seuil ne change pas la probabilité prédite.

Livrables : un script d'entraînement, le fichier `.pkl`, une API fonctionnelle et une explication des métriques.
