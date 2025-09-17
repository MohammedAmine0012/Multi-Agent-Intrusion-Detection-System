from scapy.all import sniff, IP, TCP
import joblib
import pandas as pd
import requests
import time

MODEL_PATH = 'model_HTTP.joblib'
ORCHESTRATOR_URL = 'http://localhost:5000/alert'

clf = joblib.load(MODEL_PATH)
print('Modèle HTTP chargé.')

flows = {}

# Fonction appelée à chaque paquet capturé
def process_packet(pkt):
    if IP in pkt and TCP in pkt and pkt[TCP].dport == 80:
        key = (pkt[IP].src, pkt[IP].dst, pkt[TCP].sport, pkt[TCP].dport)
        if key not in flows:
            flows[key] = {'packet_count': 0, 'byte_count': 0, 'start_time': time.time()}
        flows[key]['packet_count'] += 1
        flows[key]['byte_count'] += len(pkt)
        # Pour le POC, on fait l'inférence après 10 paquets
        if flows[key]['packet_count'] == 10:
            features = {
                ' Destination Port': pkt[TCP].dport,
                ' Flow Duration': int((time.time() - flows[key]['start_time']) * 1e6),
                ' Total Fwd Packets': flows[key]['packet_count'],
                ' Total Length of Fwd Packets': flows[key]['byte_count'],
                # ... autres features à compléter si besoin
            }
            # Adapter les features pour matcher le modèle
            X = pd.DataFrame([features])
            for col in clf.feature_names_in_:
                if col not in X.columns:
                    X[col] = 0
            X = X[clf.feature_names_in_]
            pred = clf.predict(X)[0]
            proba = clf.predict_proba(X)[0][1]
            if pred == 1:
                print(f'ALERTE : Attaque HTTP détectée sur flow {key} (proba={proba:.3f})')
                alert = {
                    'protocol': 'HTTP',
                    'message': f'Attaque HTTP détectée sur flow {key}',
                    'proba': float(proba)
                }
                try:
                    requests.post(ORCHESTRATOR_URL, json=alert)
                except Exception as e:
                    print(f'Erreur lors de l\'envoi de l\'alerte : {e}')
            else:
                print(f'Flow {key} BENIGN (proba attaque={proba:.3f})')
            del flows[key]

print('Démarrage de la capture réseau (Ctrl+C pour arrêter)...')
sniff(prn=process_packet, store=0) 