import requests

url = "http://127.0.0.1:5000/predict"

data = {
    "claimAmount": 20000,
    "daysSincePolicy": 150,
    "customerAge": 35,
    "priorClaims": 1
}

response = requests.post(url, json=data)

print(response.json())