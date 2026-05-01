import pandas as pd
import joblib
import numpy as np

from xgboost import XGBClassifier
from imblearn.over_sampling import SMOTE
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, roc_auc_score

from src.preprocess import preprocess   # IMPORTANT FIX

# Load dataset
train = pd.read_csv("data/transactions_train.csv")

# Preprocess
train = preprocess(train)

# Split features and target
X = train.drop("is_fraud", axis=1)
y = train["is_fraud"]

# Handle imbalance
smote = SMOTE()
X_res, y_res = smote.fit_resample(X, y)

# Train/validation split
X_train, X_val, y_train, y_val = train_test_split(
    X_res, y_res, test_size=0.2, random_state=42
)

# Model
model = XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.1,
    scale_pos_weight=5,
    use_label_encoder=False,
    eval_metric='logloss'
)

model.fit(X_train, y_train)

# Predictions
y_prob = model.predict_proba(X_val)[:, 1]

# Threshold tuning
threshold = 0.3
y_pred = (y_prob > threshold).astype(int)

# Evaluation
print("\n=== MODEL PERFORMANCE ===")
print(classification_report(y_val, y_pred))
print("ROC AUC:", roc_auc_score(y_val, y_prob))

# Save model
joblib.dump(model, "models/model.pkl")

print("\n✅ Model saved successfully!")