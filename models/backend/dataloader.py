import pandas as pd
import numpy as np
import os

def generate_synthetic_data():
    """Generates a synthetic insurance claims dataset."""
    np.random.seed(42)
    n_samples = 5000
    
    data = {
        'claim_amount': np.random.randint(1000, 50000, n_samples),
        'days_since_policy': np.random.randint(1, 365, n_samples),
        'customer_age': np.random.randint(18, 70, n_samples),
        'num_prior_claims': np.random.randint(0, 5, n_samples),
        'policy_type': np.random.choice(['Auto', 'Home', 'Health'], n_samples),
        'claim_type': np.random.choice(['Accident', 'Theft', 'Medical', 'Natural Disaster'], n_samples),
        'is_fraud': np.random.choice([0, 1], n_samples, p=[0.95, 0.05]) # 5% Fraud Rate
    }
    
    # Add some logic to make fraud patterns slightly detectable
    # Fraud often involves high amounts and recent policies
    fraud_indices = np.where(data['is_fraud'] == 1)[0]
    data['claim_amount'][fraud_indices] = np.random.randint(20000, 100000, len(fraud_indices))
    data['days_since_policy'][fraud_indices] = np.random.randint(1, 30, len(fraud_indices))
    
    df = pd.DataFrame(data)
    
    # Ensure directories exist
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/raw_data.csv', index=False)
    print("Synthetic data generated and saved to data/raw_data.csv")
    return df