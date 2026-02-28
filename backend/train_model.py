"""
Model training script for AthleteGuard AI backend.

This script reads a dataset located at `data/final_project_dataset.csv` (relative
to the project root), performs basic preprocessing, trains a
RandomForestClassifier, evaluates the model, and saves the trained model
along with auxiliary files to a `models/` directory inside the backend.

Usage:
    python train_model.py

Requirements: pandas, numpy, scikit-learn, pickle, os
"""

import os
import pandas as pd
import numpy as np
import pickle

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def load_dataset(path: str) -> pd.DataFrame:
    """Load dataset from CSV and return DataFrame."""
    if not os.path.exists(path):
        raise FileNotFoundError(f"Dataset not found at: {path}")
    return pd.read_csv(path)


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values and encode categorical variables.

    - Numeric columns: fill missing with median.
    - Categorical columns: fill missing with mode and one-hot encode.
    """
    # fill missing values
    for col in df.columns:
        if df[col].dtype in [np.float64, np.int64]:
            df[col].fillna(df[col].median(), inplace=True)
        else:
            df[col].fillna(df[col].mode()[0], inplace=True)

    # assume last column is target; do not encode it
    predictors = df.columns[:-1]
    X = pd.get_dummies(df[predictors], drop_first=True)
    return X


def save_pickle(obj, path: str) -> None:
    """Serialize object to specified path using pickle."""
    with open(path, "wb") as f:
        pickle.dump(obj, f)


def main():
    # determine paths
    base_dir = os.path.dirname(__file__)
    # after restructuring the dataset lives inside backend/data
    data_path = os.path.join(base_dir, "data", "final_project_dataset.csv")
    models_dir = os.path.join(base_dir, "models")
    os.makedirs(models_dir, exist_ok=True)

    print("Loading dataset...")
    df = load_dataset(data_path)

    if df.shape[0] == 0:
        raise ValueError("Dataset is empty")

    target_col = df.columns[-1]
    y = df[target_col]
    X = preprocess(df)

    features = list(X.columns)

    # split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y if len(np.unique(y)) > 1 else None
    )

    # model training
    clf = RandomForestClassifier(random_state=42)
    clf.fit(X_train, y_train)

    # evaluation
    y_pred = clf.predict(X_test)
    acc = accuracy_score(y_test, y_pred)

    print(f"Model accuracy: {acc:.4f}")
    print("\nClassification report:")
    print(classification_report(y_test, y_pred))
    print("\nConfusion matrix:")
    print(confusion_matrix(y_test, y_pred))

    # save artifacts
    save_pickle(clf, os.path.join(models_dir, "injury_model.pkl"))
    save_pickle(features, os.path.join(models_dir, "features.pkl"))
    # encoders not used because we applied one-hot encoding on the fly
    save_pickle({}, os.path.join(models_dir, "encoders.pkl"))

    print("\nArtifacts saved in models/ directory")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Train injury risk model")
    parser.add_argument(
        "--data",
        help="Path to CSV dataset (overrides default)",
        default=None
    )
    args = parser.parse_args()

    if args.data:
        # call main but override data_path inside
        base_dir = os.path.dirname(__file__)
        models_dir = os.path.join(base_dir, "models")
        os.makedirs(models_dir, exist_ok=True)

        print(f"Loading dataset from custom location: {args.data}")
        df = load_dataset(args.data)

        if df.shape[0] == 0:
            raise ValueError("Dataset is empty")

        target_col = df.columns[-1]
        y = df[target_col]
        X = preprocess(df)

        features = list(X.columns)

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y if len(np.unique(y)) > 1 else None
        )

        clf = RandomForestClassifier(random_state=42)
        clf.fit(X_train, y_train)

        y_pred = clf.predict(X_test)
        acc = accuracy_score(y_test, y_pred)

        print(f"Model accuracy: {acc:.4f}")
        print("\nClassification report:")
        print(classification_report(y_test, y_pred))
        print("\nConfusion matrix:")
        print(confusion_matrix(y_test, y_pred))

        save_pickle(clf, os.path.join(models_dir, "injury_model.pkl"))
        save_pickle(features, os.path.join(models_dir, "features.pkl"))
        save_pickle({}, os.path.join(models_dir, "encoders.pkl"))

        print("\nArtifacts saved in models/ directory")
    else:
        main()
