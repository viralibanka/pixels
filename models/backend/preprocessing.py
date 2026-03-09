import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler

def preprocess_data(df):
    """Prepares data for modeling."""
    # 1. Handle Categorical Variables
    label_encoders = {}
    categorical_cols = ['policy_type', 'claim_type']
    
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        label_encoders[col] = le
        
    # 2. Define Features and Target
    X = df.drop('is_fraud', axis=1)
    y = df['is_fraud']
    
    # 3. Train-Test Split (Stratified to keep fraud ratio)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    # 4. Scaling Numerical Features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Save scaler for later use
    import joblib
    joblib.dump(scaler, 'models/scaler.pkl')
    joblib.dump(label_encoders, 'models/label_encoders.pkl')
    
    return X_train_scaled, X_test_scaled, y_train, y_test