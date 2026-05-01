# 💳 Bank Fraud Detection using Machine Learning

An end-to-end **machine learning system** that detects fraudulent transactions using XGBoost. The project includes data preprocessing, model training, FastAPI backend, and a Streamlit dashboard for real-time fraud prediction.

---

# 🚀 Features

- 📊 Fraud detection using XGBoost classifier  
- ⚖️ Handles class imbalance using SMOTE  
- ⚡ Real-time prediction using FastAPI  
- 🖥️ Interactive Streamlit dashboard  
- 🔍 Risk-based output (SAFE / MEDIUM / HIGH RISK)  
- 📦 End-to-end ML pipeline (Preprocess → Train → Predict → Deploy)

---

# 🏗️ Project Structure
fraud_detection/
│
├── data/
│ ├── transactions_train.csv
│ ├── transactions_test.csv
│
├── models/
│ └── model.pkl
│
├── app/
│ ├── main.py # FastAPI backend
│ ├── streamlit_app.py # Streamlit frontend
│
├── src/
│ ├── preprocess.py
│ ├── train.py
│ ├── evaluate.py
│
├── requirements.txt
└── README.md


---

# ⚙️ Setup Instructions

## 1️⃣ Open Project Folder
```bash
cd E:\AI Intern\fraud_detection

2️⃣ Create Virtual Environment
python -m venv venv

3️⃣ Activate Virtual Environment
PowerShell
.\venv\Scripts\activate
CMD
venv\Scripts\activate
4️⃣ Install Dependencies
pip install -r requirements.txt
🧠 Model Training
Run Training
python -m src.train
Expected Output:
Model performance metrics
ROC AUC score
Model saved successfully → models/model.pkl
🚀 Run FastAPI Backend
Start API Server
uvicorn app.main:app --reload
Open in browser:
http://127.0.0.1:8000
📌 Test API (Important)

Open Swagger UI:

http://127.0.0.1:8000/docs
Steps:
Click /predict
Click Try it out
Enter JSON input:
{
  "amount": 500,
  "transaction_type": 1,
  "merchant_category": 2,
  "country": 0,
  "hour": 14,
  "device_risk_score": 0.3,
  "ip_risk_score": 0.2
}
Click Execute
Output Example:
{
  "fraud_probability": 0.87,
  "prediction": 1,
  "risk_level": "HIGH RISK 🚨"
}
🖥️ Run Streamlit Dashboard
Open NEW Terminal
Step 1: Activate environment
.\venv\Scripts\activate
Step 2: Run Streamlit
streamlit run app/streamlit_app.py
🌐 Open Dashboard
http://localhost:8501
📌 How to Use UI
Enter transaction details:
Amount
Transaction Type
Merchant Category
Country
Hour
Device Risk Score
IP Risk Score
Click:
Check Fraud
View result:
Fraud Probability
Risk Level (SAFE / MEDIUM / HIGH)
🔁 Full System Flow
Dataset → Preprocessing → Model Training → FastAPI → Streamlit UI → Prediction Output
🧪 Model Details
Algorithm: XGBoost Classifier
Imbalance Handling: SMOTE
Metrics: Precision, Recall, ROC-AUC
Output: Fraud Probability + Risk Level