import os
import pandas as pd

# Dossier contenant les CSV
DATA_FOLDER = r"MachineLearningCSV/MachineLearningCSV/MachineLearningCVE"

# Ports par protocole
PORTS = {
    'HTTP': [80],
    'SSH': [22],
    'FTP': [21]
}

# Lister tous les fichiers CSV
csv_files = [f for f in os.listdir(DATA_FOLDER) if f.endswith('.csv')]

# Charger et concaténer tous les fichiers
all_data = []
for csv_file in csv_files:
    file_path = os.path.join(DATA_FOLDER, csv_file)
    try:
        df = pd.read_csv(file_path, low_memory=False)
        all_data.append(df)
    except Exception as e:
        print(f"Erreur lors de la lecture de {csv_file}: {e}")

# Fusionner tous les DataFrames
full_df = pd.concat(all_data, ignore_index=True)
print(f"Données totales chargées: {full_df.shape}")

# Nettoyer les valeurs manquantes
full_df = full_df.dropna()
print(f"Après suppression des valeurs manquantes: {full_df.shape}")

# Filtrer et sauvegarder par protocole
for proto, ports in PORTS.items():
    df_proto = full_df[full_df[' Destination Port'].isin(ports)]
    out_path = f"{proto}_CICIDS2017.csv"
    df_proto.to_csv(out_path, index=False)
    print(f"{proto}: {df_proto.shape} lignes sauvegardées dans {out_path}") 