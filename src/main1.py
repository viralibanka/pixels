import os

from data_loader import load_data
from preprocessing import preprocess_data
from training import train_models
from evaluation import evaluate_model


def main():

    # Get current script directory
    current_dir = os.path.dirname(os.path.abspath(__file__))

    # Build correct dataset path
    data_path = os.path.join(current_dir, "processed_data.csv")

    # Load dataset
    data = load_data(data_path)

    # Check if dataset loaded
    if data is None:
        print("Error: Dataset not loaded. Check the file path.")
        return

    # Preprocess data
    X, y = preprocess_data(data)

    # Train models
    rf_model, dt_model, xgb_model = train_models(X, y)

    print("\nRandom Forest Evaluation:")
    evaluate_model(rf_model, X, y)

    print("\nDecision Tree Evaluation:")
    evaluate_model(dt_model, X, y)

    print("\nXGBoost Evaluation:")
    evaluate_model(xgb_model, X, y)


if __name__ == "__main__":
    main()