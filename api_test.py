import requests

# Démarrer app.py avant de lancer ce fichier
url = 'http://127.0.0.1:5000/predict'

# Deux clients à tester
clients = [
    {'Age': 42, 'Account_Manager': 0, 'Years': 7.22, 'Num_Sites': 8},
    {'Age': 50, 'Account_Manager': 1, 'Years': 9, 'Num_Sites': 15}
]

# Envoyer chaque client à l'API sous forme de formulaire
for client in clients:
    response = requests.post(url, data=client)
    print('Client :', client)
    print('Code HTTP :', response.status_code)
    print('Prédiction :', response.json())
    print()
