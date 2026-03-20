import pandas as pd
from sklearn.preprocessing import LabelEncoder

def preprocess_data(df):

    df = df.copy()

    # Automatically detect categorical columns
    categorical_cols = df.select_dtypes(include=['object']).columns

    le = LabelEncoder()

    for col in categorical_cols:
        df[col] = le.fit_transform(df[col])

    # Separate features and target
    if 'fraud' not in df.columns:
        print("Error: 'fraud' column not found in dataset")
        return None, None

    X = df.drop('fraud', axis=1)
    y = df['fraud']

    return X, y