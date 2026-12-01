
import pandas as pd
import numpy as np
import os
import joblib

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

file_path = "data/iiit_delhi/academic_building_hourly.csv"

print("Loading hourly dataset...")

df = pd.read_csv(file_path)
df["timestamp"] = pd.to_datetime(df["timestamp"])
df = df.sort_values("timestamp").set_index("timestamp")

# Create a continuous hourly timeline
df = df.asfreq("h")

# Create previous consumption features
df["previous_hour"] = df["energy_kwh"].shift(1)
df["previous_24_hours"] = df["energy_kwh"].shift(24)
df["previous_7_days"] = df["energy_kwh"].shift(168)

# Rolling average features (using past readings only)
df["average_24_hours"] = (
    df["energy_kwh"].shift(1).rolling(24).mean()
)

df["average_7_days"] = (
    df["energy_kwh"].shift(1).rolling(168).mean()
)

# Calendar features
df["hour"] = df.index.hour
df["day"] = df.index.day
df["month"] = df.index.month
df["day_of_week"] = df.index.day_of_week
df["year"] = df.index.year
df["is_weekend"] = (df["day_of_week"] >= 5).astype(int)

features = [
    "previous_hour",
    "previous_24_hours",
    "previous_7_days",
    "average_24_hours",
    "average_7_days",
    "hour",
    "day",
    "month",
    "day_of_week",
    "year",
    "is_weekend"
]

# Keep only rows with valid target and features
df = df.dropna(subset=features + ["energy_kwh"])

X = df[features]
y = df["energy_kwh"]

# Chronological split
split_index = int(len(df) * 0.8)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Linear Regression
print("\nTraining improved Linear Regression...")

lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)

# Random Forest
print("\nTraining improved Random Forest...")

rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

# Evaluation
def evaluate_model(actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))

    nonzero = actual != 0

    mape = np.mean(
        np.abs(
            (actual[nonzero] - predicted[nonzero])
            / actual[nonzero]
        )
    ) * 100

    return mae, rmse, mape

lr_results = evaluate_model(y_test, lr_predictions)
rf_results = evaluate_model(y_test, rf_predictions)

print("\n========== IMPROVED MODEL RESULTS ==========")

print("\nLINEAR REGRESSION")
print("MAE:", lr_results[0])
print("RMSE:", lr_results[1])
print("MAPE:", lr_results[2], "%")

print("\nRANDOM FOREST")
print("MAE:", rf_results[0])
print("RMSE:", rf_results[1])
print("MAPE:", rf_results[2], "%")

# Save improved results
results = pd.DataFrame({
    "Model": ["Improved Linear Regression", "Improved Random Forest"],
    "MAE": [lr_results[0], rf_results[0]],
    "RMSE": [lr_results[1], rf_results[1]],
    "MAPE": [lr_results[2], rf_results[2]]
})

os.makedirs("results", exist_ok=True)

results.to_csv(
    "results/improved_model_comparison.csv",
    index=False
)
# Save trained models for Streamlit dashboard

joblib.dump(
    {
        "lr_model": lr_model,
        "rf_model": rf_model,
        "features": features
    },
    "results/improved_energy_models.joblib"
)

print("\nTrained models saved successfully!")
print("\nSaved to results/improved_model_comparison.csv")
