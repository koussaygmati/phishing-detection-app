# backend/app.py
from flask import Flask, request, jsonify
import pandas as pd
import numpy as np
import joblib
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)

# Charger dataset et entraîner modèle (ou charger un modèle sauvegardé)
df = pd.read_csv('phishing_dataset.csv')
X = df.drop('Result', axis=1)
y = df['Result']

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

model = RandomForestClassifier()
model.fit(X_scaled, y)

# Sauvegarder le scaler et le modèle
joblib.dump(scaler, 'scaler.joblib')
joblib.dump(model, 'model.joblib')

# Ou charger les modèles déjà sauvegardés (en prod)
scaler = joblib.load('scaler.joblib')
model = joblib.load('model.joblib')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = data.get('features')
    if not features:
        return jsonify({'error': 'Aucune feature reçue'}), 400
    
    # Transformer les données reçues
    features_np = np.array(features).reshape(1, -1)
    features_scaled = scaler.transform(features_np)
    
    pred = model.predict(features_scaled)[0]
    return jsonify({'prediction': int(pred)})

if __name__ == '__main__':
    app.run(debug=True)
