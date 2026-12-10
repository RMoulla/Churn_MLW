# TP débutant MLOps : du modèle à une API

Objectif : entraîner une régression logistique, sauvegarder le modèle, puis l'utiliser avec Flask.

## Les fichiers

- `data/customer_churn.csv` : les données de 900 clients, sans la colonne Total_Purchase.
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

Le pipeline applique `StandardScaler` aux quatre colonnes numériques puis entraîne une régression logistique. Le scaler et le modèle sont sauvegardés ensemble avec `joblib.dump` dans `model/churn.pkl`. Flask charge ce pipeline avec `joblib.load` : `predict` applique automatiquement la même standardisation aux nouveaux clients.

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
  -d 'Age=42&Account_Manager=0&Years=7.22&Num_Sites=8'
```

La réponse est un JSON : `{"churn_prediction":0}` ou `{"churn_prediction":1}`.

On peut aussi ouvrir `http://127.0.0.1:5000/` pour utiliser le formulaire, ou lancer `python api_test.py` pour envoyer deux requêtes.

Le code suppose que la requête contient les quatre champs numériques de l'exemple. Il est volontairement limité à un exercice local. Arrêter Flask avec Ctrl+C et le redémarrer après un nouvel entraînement. Charger uniquement le modèle fourni ou créé par votre script.

## À faire

1. Exécuter l'entraînement et repérer le fichier `.pkl`.
2. Démarrer Flask et envoyer la requête d'exemple.
3. Modifier `Years` et `Num_Sites`, puis renvoyer la requête.
4. Expliquer le rôle de `train.py`, du fichier `.pkl` et de `app.py`.

## 5. Construire et tester avec Docker

Dans Codespaces, Docker est disponible dans le terminal. Sur votre ordinateur, Docker doit être installé et démarré.

```bash
docker build -t churn .
docker run --rm churn python -m pytest -v tests/
```

Le répertoire `tests/` contient quatre tests :

- `tests/test_app.py` : vérifier l'affichage du formulaire et la réponse de prédiction.
- `tests/test_train.py` : vérifier que `train.py` sauvegarde une régression logistique entraînée sur quatre variables, puis que le modèle rechargé prédit les résultats attendus.

Les tests de l'application utilisent `app.test_client()`, sans démarrer de serveur ni ouvrir de port. Dans `tests/test_train.py`, `import train` exécute l'entraînement et sauvegarde le modèle. Les deux tests vérifient ensuite les coefficients appris et une prédiction du modèle rechargé. Dans le pipeline, cela se passe dans le conteneur de test jetable ; en lançant pytest directement en local, `model/churn.pkl` est réécrit.

Pour utiliser ensuite l'interface :

```bash
docker run --rm -p 5000:5000 churn
```

Ouvrir le port 5000 depuis l'onglet **Ports** de Codespaces. Arrêter l'application avec Ctrl+C.

Le `Dockerfile` embarque le modèle déjà entraîné et lance Flask avec Gunicorn, sans mode debug. Pour garder ce TP simple, l'image contient également pytest et les scripts de test.

## 6. Comprendre le pipeline GitHub Actions

Le fichier `.github/workflows/ci-cd.yml` décrit les étapes automatiques :

1. Récupérer le code du dépôt.
2. Construire l'image Docker.
3. Exécuter les quatre tests du répertoire `tests/` avec pytest dans Docker, sans serveur.
4. Si tout réussit sur `main`, publier cette même image sur GitHub Container Registry (GHCR).

`api_test.py` reste un exercice manuel pour envoyer des requêtes à une application démarrée ; il n'est pas utilisé par le pipeline.

Le pipeline se lance uniquement à chaque push sur `main`. Les résultats sont visibles dans l'onglet **Actions** du dépôt.

La connexion au registry utilise le `GITHUB_TOKEN` fourni automatiquement par GitHub et la permission `packages: write` du workflow. Aucun mot de passe n'est à ajouter au code.

Deux tags sont publiés : `ghcr.io/rmoulla/churn_mlw:latest` et un tag avec l'identifiant du commit. Le tag du commit permet de retrouver une version précise.

Pour lancer l'image publiée :

```bash
docker pull ghcr.io/rmoulla/churn_mlw:latest
docker run --rm -p 5000:5000 ghcr.io/rmoulla/churn_mlw:latest
```

Si le package est privé, une connexion à GHCR avec un compte autorisé est nécessaire avant le téléchargement. La publication ne change pas automatiquement sa visibilité.

Il s'agit de livraison continue : l'image est prête à être lancée. Le workflow ne déploie pas de serveur permanent.

### Exercice

Remplacer une prédiction attendue dans `tests/test_app.py` par une mauvaise valeur, puis envoyer le changement sur `main`. Observer le test rouge dans **Actions** : l'image n'est pas publiée. Corriger la valeur et envoyer la correction sur `main`. Vérifier que le pipeline devient vert et retrouver l'image dans **Packages**.
