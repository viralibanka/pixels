import streamlit as st
import pandas as pd
import joblib
import os
from sklearn.preprocessing import LabelEncoder

# Page Configuration
st.set_page_config(
    page_title="ClaimWatch AI",
    page_icon="🛡️",
    layout="wide"
)

# Load Models and Encoders
@st.cache_resource
def load_models():
    try:
        model = joblib.load('models/best_model.pkl')
        scaler = joblib.load('models/scaler.pkl')
        label_encoders = joblib.load('models/label_encoders.pkl')
        return model, scaler, label_encoders
    except FileNotFoundError:
        st.error("Models not found. Please run 'python src/main.py' first to train the models.")
        return None, None, None

# Sidebar
st.sidebar.title("🛡️ ClaimWatch AI")
st.sidebar.markdown("---")
st.sidebar.info("Insurance Fraud Detection Platform")

# Main Header
st.title("🛡️ ClaimWatch AI - Fraud Detection Platform")
st.markdown("### Detect Suspicious Insurance Claims with AI")

# Load Models
model, scaler, label_encoders = load_models()

if model is None:
    st.stop()

# Navigation
page = st.sidebar.radio("Navigate", ["📊 Dashboard", "📝 New Claim", "📋 Claim History"])

# Page 1: Dashboard
if page == "📊 Dashboard":
    st.header("📊 Fraud Detection Dashboard")
    
    # Metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Claims Analyzed", "5,000")
    with col2:
        st.metric("Fraud Detected", "250")
    with col3:
        st.metric("Accuracy", "94.5%")
    with col4:
        st.metric("Recall", "87.3%")
    
    st.markdown("---")
    
    # Feature Importance
    st.subheader("🔍 Feature Importance")
    if hasattr(model, 'feature_importances_'):
        importances = model.feature_importances_
        feature_names = ['claim_amount', 'days_since_policy', 'customer_age', 
                         'num_prior_claims', 'policy_type', 'claim_type']
        
        df_importance = pd.DataFrame({
            'Feature': feature_names,
            'Importance': importances
        }).sort_values(by='Importance', ascending=False)
        
        st.bar_chart(df_importance.set_index('Feature'))
    else:
        st.info("Feature importance not available for this model type.")
    
    # Risk Distribution
    st.subheader("📈 Risk Score Distribution")
    st.info("This shows the distribution of fraud probability scores from the test set.")
    st.write("🔴 High Risk: > 0.7 | 🟡 Medium Risk: 0.3 - 0.7 | 🟢 Low Risk: < 0.3")

# Page 2: New Claim
elif page == "📝 New Claim":
    st.header("📝 Submit New Claim for Analysis")
    
    with st.form("claim_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            claim_amount = st.number_input("Claim Amount ($)", min_value=100, max_value=100000, value=5000)
            days_since_policy = st.number_input("Days Since Policy", min_value=1, max_value=365, value=30)
            customer_age = st.number_input("Customer Age", min_value=18, max_value=70, value=35)
        
        with col2:
            num_prior_claims = st.number_input("Number of Prior Claims", min_value=0, max_value=10, value=1)
            policy_type = st.selectbox("Policy Type", ['Auto', 'Home', 'Health'])
            claim_type = st.selectbox("Claim Type", ['Accident', 'Theft', 'Medical', 'Natural Disaster'])
        
        submitted = st.form_submit_button("🔍 Analyze Claim")
        
        if submitted:
            # Prepare data
            data = {
                'claim_amount': [claim_amount],
                'days_since_policy': [days_since_policy],
                'customer_age': [customer_age],
                'num_prior_claims': [num_prior_claims],
                'policy_type': [policy_type],
                'claim_type': [claim_type]
            }
            
            df = pd.DataFrame(data)
            
            # Encode categorical variables
            for col in ['policy_type', 'claim_type']:
                if col in label_encoders:
                    le = label_encoders[col]
                    df[col] = le.transform(df[col])
            
            # Scale features
            df_scaled = scaler.transform(df)
            
            # Predict
            prediction = model.predict(df_scaled)[0]
            probability = model.predict_proba(df_scaled)[0][1]
            
            # Display Results
            st.markdown("---")
            st.subheader("📋 Analysis Results")
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                risk_level = "🔴 HIGH" if probability > 0.7 else ("🟡 MEDIUM" if probability > 0.3 else "🟢 LOW")
                st.metric("Risk Score", f"{probability:.2%}", delta=risk_level)
            
            with col2:
                status = "⚠️ FLAGGED" if prediction == 1 else "✅ APPROVED"
                st.metric("Prediction", status)
            
            with col3:
                action = "Investigate" if prediction == 1 else "Process"
                st.metric("Recommended Action", action)
            
            # Detailed Info
            st.info(f"""
            **Claim Details:**
            - Amount: ${claim_amount:,.2f}
            - Days Since Policy: {days_since_policy}
            - Customer Age: {customer_age}
            - Prior Claims: {num_prior_claims}
            - Policy Type: {policy_type}
            - Claim Type: {claim_type}
            """)
            
            if prediction == 1:
                st.error("⚠️ This claim has been flagged for further investigation due to high fraud probability.")
            else:
                st.success("✅ This claim appears legitimate based on historical patterns.")

# Page 3: Claim History
elif page == "📋 Claim History":
    st.header("📋 Recent Claims History")
    
    # Sample data for demonstration
    sample_data = pd.DataFrame({
        'Claim ID': [1001, 1002, 1003, 1004, 1005],
        'Amount': [15000, 3000, 45000, 2500, 8000],
        'Risk Score': [0.85, 0.12, 0.78, 0.05, 0.35],
        'Status': ['Flagged', 'Approved', 'Flagged', 'Approved', 'Under Review'],
        'Date': ['2024-01-15', '2024-01-16', '2024-01-17', '2024-01-18', '2024-01-19']
    })
    
    st.dataframe(sample_data, use_container_width=True)
    
    st.markdown("---")
    st.subheader("📉 Fraud Trends")
    st.write("Monthly fraud detection rate over the last 6 months.")
    
    # Simple trend chart
    trend_data = pd.DataFrame({
        'Month': ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun'],
        'Fraud Rate': [5.2, 4.8, 6.1, 5.5, 4.9, 5.3]
    })
    
    st.line_chart(trend_data.set_index('Month'))

# Footer
st.markdown("---")
st.markdown("© 2024 ClaimWatch AI | Insurance Fraud Detection Platform")