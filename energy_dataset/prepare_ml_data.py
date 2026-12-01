
import pandas as pd
import os

input_file = "data/iiit_delhi/academic_building_hourly.csv"
output_folder = "data/iiit_delhi"

print("Loading hourly dataset...")

df = pd.read_csv(input_file)

df["timestamp"] = pd.to_datetime(df["timestamp"])

# Remove missing energy readings
df = df.dropna(subset=["energy_kwh"]).copy()

# Keep non-negative energy readings
df = df[df["energy_kwh"] >= 0].copy()

# Create time-based features
df["hour"] = df["timestamp"].dt.hour
df["day"] = df["timestamp"].dt.day
df["month"] = df["timestamp"].dt.month
df["day_of_week"] = df["timestamp"].dt.dayofweek
df["year"] = df["timestamp"].dt.year

# Weekend indicator
df["is_weekend"] = (
    df["day_of_week"] >= 5
).astype(int)

# Save prepared dataset
output_file = os.path.join(
    output_folder,
    "academic_building_ml.csv"
)

df.to_csv(output_file, index=False)

print("\nMachine learning dataset created!")

print("Total records:", len(df))

print("\nFeatures:")
print(df.columns.tolist())

print("\nFirst 5 records:")
print(df.head())

print("\nSaved to:", output_file)
