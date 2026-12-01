
import pandas as pd
import numpy as np
import os

from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error

file_path = "data/iiit_delhi/academic_building_ml.csv"

print("Loading machine learning dataset...")

df = pd.read_csv(file_path)

# Features and target
features = [
    "hour",
    "day",
    "month",
    "day_of_week",
    "year",
    "is_weekend"
]

X = df[features]
y = df["energy_kwh"]

# Chronological 80:20 split
split_index = int(len(df) * 0.8)

X_train = X.iloc[:split_index]
X_test = X.iloc[split_index:]

y_train = y.iloc[:split_index]
y_test = y.iloc[split_index:]

print("\nTraining records:", len(X_train))
print("Testing records:", len(X_test))

# Linear Regression
print("\nTraining Linear Regression...")

lr_model = LinearRegression()
lr_model.fit(X_train, y_train)

lr_predictions = lr_model.predict(X_test)

# Random Forest
print("\nTraining Random Forest...")

rf_model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

rf_model.fit(X_train, y_train)

rf_predictions = rf_model.predict(X_test)

# Evaluation function
def evaluate_model(actual, predicted):
    mae = mean_absolute_error(actual, predicted)

    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )

    # Avoid division by zero in MAPE
    nonzero = actual != 0

    mape = np.mean(
        np.abs(
            (actual[nonzero] - predicted[nonzero])
            / actual[nonzero]
        )
    ) * 100

    return mae, rmse, mape

# Results
lr_results = evaluate_model(y_test, lr_predictions)
rf_results = evaluate_model(y_test, rf_predictions)

print("\n========== MODEL RESULTS ==========")

print("\nLINEAR REGRESSION")
print("MAE:", lr_results[0])
print("RMSE:", lr_results[1])
print("MAPE:", lr_results[2], "%")

print("\nRANDOM FOREST")
print("MAE:", rf_results[0])
print("RMSE:", rf_results[1])
print("MAPE:", rf_results[2], "%")

# Save results
results = pd.DataFrame({
    "Model": ["Linear Regression", "Random Forest"],
    "MAE": [lr_results[0], rf_results[0]],
    "RMSE": [lr_results[1], rf_results[1]],
    "MAPE": [lr_results[2], rf_results[2]]
})

os.makedirs("results", exist_ok=True)

results.to_csv(
    "results/model_comparison.csv",
    index=False
)

print("\nResults saved to results/model_comparison.csv")
