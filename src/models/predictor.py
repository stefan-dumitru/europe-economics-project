import joblib
import pandas as pd
from pathlib import Path


def predict_future(df, country, indicator, years_ahead=4):
    BASE_DIR = Path(__file__).resolve().parent
    MODEL_PATH = BASE_DIR / "predictions" / f"{country}_{indicator}.joblib"

    model = joblib.load(MODEL_PATH)

    history = (
        df[df["Country"] == country]
        .sort_values("Year")
        .tail(2)
    )

    year = history["Year"].iloc[-1]
    lag1 = history[indicator].iloc[-1]
    lag2 = history[indicator].iloc[-2]

    predictions = []

    for _ in range(years_ahead):
        year += 1

        X = pd.DataFrame([[year, lag1, lag2]],
                         columns=["Year", "lag1", "lag2"])

        y_pred = model.predict(X)[0]

        predictions.append({
            "Year": year,
            "Prediction": round(y_pred, 2)
        })

        lag2 = lag1
        lag1 = y_pred

    return predictions