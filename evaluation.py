import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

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

    # Risk Scoring
    risk_threshold = 0.5
    risk_scores = y_pred_proba
    flagged_claims = risk_scores > risk_threshold

    print("\n--- Decision Support ---")
    print(f"Total Claims Analyzed: {len(y_test)}")
    print(f"Flagged for Investigation: {sum(flagged_claims)}")

    if y_test.sum() > 0:
        fraud_rate = y_test[flagged_claims].sum() / y_test.sum()
        print(f"Fraud Detection Rate (Recall): {fraud_rate:.2%}")
    else:
        print("Fraud Detection Rate: No fraud cases in test set")

    # Create models folder if it doesn't exist
    os.makedirs("models", exist_ok=True)

    # Confusion Matrix Visualization
    plt.figure(figsize=(8, 5))
    sns.heatmap(confusion_matrix(y_test, y_pred), annot=True, fmt='d', cmap='Blues')
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")

    plt.savefig("models/confusion_matrix.png")
    plt.close()

    print("Confusion Matrix saved to models/confusion_matrix.png")