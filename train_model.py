import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

DATA_FILE = "data/electricity_data.csv"
MODEL_FILE = "model/electricity_model.pkl"

FEATURES = ["temperature", "humidity", "hour", "day_of_week", "is_weekend"]
TARGET = "consumption_kwh"

def train():
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(
            f"{DATA_FILE} not found. Run `python generate_dataset.py` first."
        )

    data = pd.read_csv(DATA_FILE)
    X = data[FEATURES]
    y = data[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    pipeline = Pipeline([
        ("scaler", StandardScaler()),
        ("regressor", RandomForestRegressor(
            n_estimators=150, max_depth=12, random_state=42, n_jobs=-1
        ))
    ])
    pipeline.fit(X_train, y_train)

    predictions = pipeline.predict(X_test)
    metrics = {
        "mae": float(mean_absolute_error(y_test, predictions)),
        "rmse": float(mean_squared_error(y_test, predictions) ** 0.5),
        "r2": float(r2_score(y_test, predictions))
    }

    os.makedirs("model", exist_ok=True)
    joblib.dump({"pipeline": pipeline, "features": FEATURES, "metrics": metrics}, MODEL_FILE)

    print("Model trained and saved:", MODEL_FILE)
    print(f"MAE: {metrics['mae']:.3f} kWh")
    print(f"RMSE: {metrics['rmse']:.3f} kWh")
    print(f"R²: {metrics['r2']:.3f}")

if __name__ == "__main__":
    train()
