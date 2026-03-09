from flask import Flask, request, jsonify
from predict import detect_fraud

app = Flask(__name__)

@app.route("/")
def home():
    return "ClaimWatch AI Fraud Detection API Running"

@app.route("/predict", methods=["POST"])
def predict():

    input_data = request.json["data"]

    result = detect_fraud(input_data)

    return jsonify({
        "prediction": result
    })

if __name__ == "__main__":
    app.run(debug=True)