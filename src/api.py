from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import numpy as np

app = Flask(__name__)
CORS(app)

# Load model
model = joblib.load("model.pkl")

@app.route('/')
def home():
    return "API Running"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        claim_amount = float(data['claim_amount'])
        days_since_policy = float(data['days_since_policy'])
        customer_age = float(data['customer_age'])
        prior_claims = float(data['prior_claims'])

        features = np.array([[claim_amount, days_since_policy, customer_age, prior_claims]])

        prediction = model.predict(features)[0]
        confidence = max(model.predict_proba(features)[0]) * 100

        return jsonify({
            "prediction": int(prediction),
            "confidence": round(confidence, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)