import pandas as pd
import os

def load_data(file_path):
    """
    Load dataset from a CSV file
    """

    try:
        data = pd.read_csv(file_path)
        print("Data loaded successfully!")
        return data

    except FileNotFoundError:
        print("Error: File not found.")
        return None

    except Exception as e:
        print("Error while loading data:", e)
        return None


def split_features_target(data, target_column):
    """
    Split dataset into features (X) and target (y)
    """

    X = data.drop(columns=[target_column])
    y = data[target_column]

    return X, y