import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
import joblib

# Charger dataset
df = pd.read_csv('phishing_dataset.csv')

# Séparer features et cible
X = df.drop('Result', axis=1)
y = df['Result']

# Normalisation
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Entraînement
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_scaled, y)

# Sauvegarde scaler + modèle
joblib.dump(scaler, 'scaler.joblib')
joblib.dump(model, 'model.joblib')

print("Modèle et scaler sauvegardés avec succès.")
