# import streamlit as st
# import requests

# st.title("💳 Fraud Detection System")

# # Inputs
# amount = st.number_input("Amount")

# transaction_type = st.selectbox("Transaction Type", [0, 1, 2])
# merchant_category = st.selectbox("Merchant Category", [0, 1, 2, 3])
# country = st.selectbox("Country", [0, 1])

# hour = st.slider("Hour", 0, 23)

# device_risk_score = st.slider("Device Risk Score", 0.0, 1.0)
# ip_risk_score = st.slider("IP Risk Score", 0.0, 1.0)

# if st.button("Check Fraud"):

#     data = {
#         "amount": amount,
#         "transaction_type": transaction_type,
#         "merchant_category": merchant_category,
#         "country": country,
#         "hour": hour,
#         "device_risk_score": device_risk_score,
#         "ip_risk_score": ip_risk_score
#     }

#     response = requests.post("http://127.0.0.1:8000/predict", json=data)

#     result = response.json()

#     st.write("Fraud Probability:", result["fraud_probability"])

#     if result["fraud"] == 1:
#         st.error("🚨 Fraud Detected")
#     else:
#         st.success("✅ Legit Transaction")


import streamlit as st
import requests

st.title("💳 Fraud Detection System")

amount = st.number_input("Amount")
transaction_type = st.selectbox("Transaction Type", [0, 1, 2])
merchant_category = st.selectbox("Merchant Category", [0, 1, 2, 3])
country = st.selectbox("Country", [0, 1])

hour = st.slider("Hour", 0, 23)
device_risk_score = st.slider("Device Risk Score", 0.0, 1.0)
ip_risk_score = st.slider("IP Risk Score", 0.0, 1.0)

if st.button("Check Fraud"):

    data = {
        "amount": amount,
        "transaction_type": transaction_type,
        "merchant_category": merchant_category,
        "country": country,
        "hour": hour,
        "device_risk_score": device_risk_score,
        "ip_risk_score": ip_risk_score
    }

    response = requests.post("http://127.0.0.1:8000/predict", json=data)
    result = response.json()

    st.subheader("Result")

    st.write("Fraud Probability:", result.get("fraud_probability"))

    st.success(result.get("risk_level"))