import joblib
import pandas as pd


MODEL_PATH = "models/xgboost_occupancy.pkl"
DATA_PATH = "data/final/weekly_occupancy.csv"

model = joblib.load(MODEL_PATH)


def predict_next_week():

    df = pd.read_csv(DATA_PATH)

    df["collection_week"] = pd.to_datetime(
        df["collection_week"]
    )

    latest = df["occupancy_rate"]

    features = {
        "lag_1": latest.iloc[-1],
        "lag_2": latest.iloc[-2],
        "lag_4": latest.iloc[-4],
        "lag_8": latest.iloc[-8],
        "lag_12": latest.iloc[-12],

        "rolling_mean_4": latest.iloc[-4:].mean(),
        "rolling_mean_12": latest.iloc[-12:].mean(),

        "month": df["collection_week"].iloc[-1].month,
        "quarter": df["collection_week"].iloc[-1].quarter,
        "year": df["collection_week"].iloc[-1].year
    }

    X = pd.DataFrame([features])

    prediction = model.predict(X)[0]

    return {
        "predicted_occupancy": round(
            float(prediction), 4
        )
    }
    
    
def predict_next_12_weeks():

    df = pd.read_csv(DATA_PATH)

    df["collection_week"] = pd.to_datetime(
        df["collection_week"]
    )

    history = df["occupancy_rate"].tolist()

    last_date = df["collection_week"].iloc[-1]

    predictions = []

    for week in range(1, 13):

        current_date = last_date + pd.Timedelta(
            weeks=week
        )

        features = {
            "lag_1": history[-1],
            "lag_2": history[-2],
            "lag_4": history[-4],
            "lag_8": history[-8],
            "lag_12": history[-12],

            "rolling_mean_4": sum(history[-4:]) / 4,
            "rolling_mean_12": sum(history[-12:]) / 12,

            "month": current_date.month,
            "quarter": current_date.quarter,
            "year": current_date.year
        }

        X = pd.DataFrame([features])

        pred = float(
            model.predict(X)[0]
        )

        history.append(pred)

        predictions.append({
            "week": week,
            "date": current_date.strftime("%Y-%m-%d"),
            "predicted_occupancy": round(pred, 4)
        })

    return predictions