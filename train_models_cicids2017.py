import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, recall_score, f1_score, classification_report
import joblib

PROTOCOLS = ['HTTP', 'SSH', 'FTP']

for proto in PROTOCOLS:
    print(f"\n=== Entraînement pour {proto} ===")
    data_path = f"{proto}_CICIDS2017.csv"
    df = pd.read_csv(data_path)

    # Features et label
    X = df.drop([' Label'], axis=1)
    y = df[' Label']

    # Nettoyage : remplacer inf/-inf par NaN puis supprimer les lignes avec NaN
    X = X.replace([np.inf, -np.inf], np.nan)
    X = X.dropna()
    y = y.loc[X.index]  # garder la cohérence X/y

    # Encodage du label (BENIGN=0, attaque=1)
    y = (y != 'BENIGN').astype(int)

    # Séparation train/test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Entraînement du modèle
    clf = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
    clf.fit(X_train, y_train)

    # Prédictions
    y_pred = clf.predict(X_test)

    # Évaluation
    print("Accuracy:", accuracy_score(y_test, y_pred))
    print("Recall:", recall_score(y_test, y_pred))
    print("F1-score:", f1_score(y_test, y_pred))
    print("\nClassification report:\n", classification_report(y_test, y_pred, target_names=['BENIGN', 'ATTACK']))

    # Sauvegarde du modèle
    model_path = f"model_{proto}.joblib"
    joblib.dump(clf, model_path)
    print(f"Modèle sauvegardé dans {model_path}") 