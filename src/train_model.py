import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Sample dataset (you can improve later)
data = {
    "claim_amount":[5000,20000,15000,7000,30000,12000,25000,4000,18000,22000],
    "days_since_policy":[100,20,50,200,10,150,30,300,60,25],
    "customer_age":[25,45,35,29,50,41,38,23,37,48],
    "prior_claims":[0,2,1,0,3,1,2,0,1,2],
    "fraud":[0,1,0,0,1,0,1,0,0,1]
}

df = pd.DataFrame(data)

X = df.drop("fraud", axis=1)
y = df["fraud"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
joblib.dump(model, "model.pkl")

print("Model trained & saved!")