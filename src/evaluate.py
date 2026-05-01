import shap
import joblib
import pandas as pd
from src.preprocess import preprocess

# Load model
model = joblib.load("models/model.pkl")

# Load test data
test = pd.read_csv("data/transactions_test.csv")
test = preprocess(test)

X = test.drop("is_fraud", axis=1)

# SHAP
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X)

# Plot
shap.summary_plot(shap_values, X)