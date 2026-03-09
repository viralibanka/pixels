import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score

def evaluate_model(model, X_test, y_test):
    """Evaluates model performance and generates reports."""
    
    # Predictions
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    # Metrics
    print("\n--- Classification Report ---")
    print(classification_report(y_test, y_pred))
    
    print(f"ROC-AUC Score: {roc_auc_score(y_test, y_pred_proba):.4f}")
    
    # Risk Scoring (Decision Support)
    risk_threshold = 0.5
    risk_scores = y_pred_proba
    flagged_claims = risk_scores > risk_threshold
    
    print(f"\n--- Decision Support ---")
    print(f"Total Claims Analyzed: {len(y_test)}")
    print(f"Flagged for Investigation: {sum(flagged_claims)}")
    print(f"Fraud Detection Rate (Recall): {y_test[flagged_claims].sum() / y_test.sum():.2%}")
    
    # Visualization
    plt.figure(figsize=(10, 6))
    sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt='d', cmap='Blues')
    plt.title('Confusion Matrix')
    plt.xlabel('Predicted')
    plt.ylabel('Actual')
    plt.savefig('models/confusion_matrix.png')
    plt.close()
    print("Confusion Matrix saved to models/confusion_matrix.png")