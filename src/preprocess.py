import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder

def preprocess(df):
    df = df.copy()

    # Drop unnecessary columns
    df = df.drop(['transaction_id', 'user_id'], axis=1)

    # Encode categorical columns
    cat_cols = ['transaction_type', 'merchant_category', 'country']

    for col in cat_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])

    # Scale amount
    scaler = StandardScaler()
    df['amount'] = scaler.fit_transform(df[['amount']])

    return df