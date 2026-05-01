# from fastapi import FastAPI
# import joblib
# import numpy as np

# app = FastAPI()

# # Load model
# model = joblib.load("models/model.pkl")

# @app.get("/")
# def home():
#     return {"message": "Fraud Detection API Running"}

# @app.post("/predict")
# def predict(data: dict):
#     values = np.array([
#         data["amount"],
#         data["transaction_type"],
#         data["merchant_category"],
#         data["country"],
#         data["hour"],
#         data["device_risk_score"],
#         data["ip_risk_score"]
#     ]).reshape(1, -1)

#     prob = model.predict_proba(values)[0][1]

#     threshold = 0.3
#     prediction = int(prob > threshold)

#     return {
#         "fraud_probability": float(prob),
#         "fraud": prediction
#     }

from fastapi import FastAPI
import joblib
import numpy as np
import pandas as pd

app = FastAPI()

model = joblib.load("models/model.pkl")

FEATURE_ORDER = [
    "amount",
    "transaction_type",
    "merchant_category",
    "country",
    "hour",
    "device_risk_score",
    "ip_risk_score"
]

@app.get("/")
def home():
    return {"message": "Fraud Detection API Running"}

@app.post("/predict")
def predict(data: dict):

    try:
        # enforce correct feature order
        values = np.array([data[col] for col in FEATURE_ORDER]).reshape(1, -1)

        prob = model.predict_proba(values)[0][1]

        threshold = 0.3
        prediction = int(prob > threshold)

        risk_level = (
            "HIGH RISK 🚨" if prob > 0.7 else
            "MEDIUM RISK ⚠️" if prob > 0.3 else
            "SAFE ✅"
        )

        return {
            "fraud_probability": float(prob),
            "prediction": prediction,
            "risk_level": risk_level
        }

    except Exception as e:
        return {"error": str(e)}