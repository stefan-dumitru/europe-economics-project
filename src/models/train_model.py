import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import joblib
from pathlib import Path


def prepare_features(df, country, indicator):
    df_c = df[df["Country"] == country].sort_values("Year")

    df_c["lag1"] = df_c[indicator].shift(1)
    df_c["lag2"] = df_c[indicator].shift(2)

    df_c = df_c.dropna()

    X = df_c[["Year", "lag1", "lag2"]]
    y = df_c[indicator]

    return X, y


def train_country_indicator_model(df, country, indicator):
    X, y = prepare_features(df, country, indicator)

    model = LinearRegression()
    model.fit(X, y)

    BASE_DIR = Path(__file__).resolve().parent
    PREDICTIONS_DIR = BASE_DIR / "predictions"
    PREDICTIONS_DIR.mkdir(parents=True, exist_ok=True)

    model_path = PREDICTIONS_DIR / f"{country}_{indicator}.joblib"
    joblib.dump(model, model_path)

    return model_path
