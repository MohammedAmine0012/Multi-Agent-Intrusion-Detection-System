import pandas as pd
import joblib
import requests

MODEL_PATH = 'model_HTTP.joblib'
DATA_PATH = 'HTTP_CICIDS2017.csv'
ORCHESTRATOR_URL = 'http://localhost:5000/alert'

# Charger le modèle
clf = joblib.load(MODEL_PATH)
print('Modèle HTTP chargé.')

# Charger un exemple de flux (première ligne du CSV)
df = pd.read_csv(DATA_PATH, nrows=1)
X = df.drop([' Label'], axis=1)

# Prédire
pred = clf.predict(X)[0]
proba = clf.predict_proba(X)[0][1]

if pred == 1:
    print(f"ALERTE : Attaque détectée ! (probabilité={proba:.3f})")
    # Envoi de l'alerte à Flask
    alert = {
        'protocol': 'HTTP',
        'message': 'Attaque HTTP détectée',
        'proba': float(proba)
    }
    try:
        r = requests.post(ORCHESTRATOR_URL, json=alert)
        print('Alerte envoyée à l\'orchestrateur Flask.')
    except Exception as e:
        print(f"Erreur lors de l'envoi de l'alerte : {e}")
else:
    print(f"Flux BENIGN (probabilité d'attaque={proba:.3f})") 