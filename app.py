from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import re
from urllib.parse import urlparse

app = Flask(__name__)
CORS(app)

# Load model and scaler
model = joblib.load('model.joblib')
scaler = joblib.load('scaler.joblib')

# --------------------------
# Helper: extract features from URL or email text
# --------------------------
def extract_features_from_text(text):
    parsed = urlparse(text)
    
    having_IP = 1 if re.search(r'\d+\.\d+\.\d+\.\d+', text) else -1
    url_length = 1 if len(text) < 54 else -1
    shortening_service = 1 if re.search(r'bit\.ly|goo\.gl', text) else -1
    having_At = 1 if '@' in text else -1
    double_slash = 1 if text.count('//') > 1 else -1
    prefix_suffix = 1 if '-' in parsed.netloc else -1
    sub_domains = 1 if parsed.netloc.count('.') <= 3 else -1

    features = [
        having_IP,
        url_length,
        shortening_service,
        having_At,
        double_slash,
        prefix_suffix,
        sub_domains
    ]
    return features

# --------------------------
# API: Predict from text input (URL or email)
# --------------------------
@app.route('/predict_text', methods=['POST'])
def predict_text():
    data = request.get_json()
    text = data.get('text')

    if not text:
        return jsonify({'error': 'No text provided'}), 400

    features = extract_features_from_text(text)
    features_scaled = scaler.transform([features])
    prediction = model.predict(features_scaled)[0]

    result = 'Phishing' if prediction == 1 else 'Légitime'
    return jsonify({'prediction': result})

if __name__ == '__main__':
    app.run(debug=True)
