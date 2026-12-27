from pathlib import Path

import pandas as pd
from sklearn.compose import ColumnTransformer, make_column_selector
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "House Price Prediction Dataset.csv"
MODEL_PATH = ROOT / "artifacts" / "house_price_model.joblib"


def load_and_split_data(data_path=DATA_PATH):
    df = pd.read_csv(data_path).dropna(subset=["Price"])
    X = df.drop(columns=["Id", "Price"])
    y = df["Price"]
    return train_test_split(X, y, test_size=0.2, random_state=42)


def create_preprocessor():
    return ColumnTransformer(
        [
            (
                "numeric",
                SimpleImputer(strategy="median"),
                make_column_selector(dtype_include="number"),
            ),
            (
                "categorical",
                Pipeline(
                    [
                        ("imputer", SimpleImputer(strategy="most_frequent")),
                        ("encoder", OneHotEncoder(handle_unknown="ignore")),
                    ]
                ),
                make_column_selector(dtype_exclude="number"),
            ),
        ]
    )
