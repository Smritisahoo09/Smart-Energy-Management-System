
import pandas as pd
import os

input_file = "data/iiit_delhi/academic_building_cleaned.csv"
output_folder = "data/iiit_delhi"

print("Loading cleaned dataset...")

df = pd.read_csv(input_file)

df["timestamp"] = pd.to_datetime(df["timestamp"], utc=True)
df = df.sort_values("timestamp")

# Calculate elapsed time between readings
df["time_gap"] = df["timestamp"].diff().dt.total_seconds()

# Calculate energy using trapezoidal integration.
# Only integrate intervals of 60 seconds or less.
df["energy_kwh"] = (
    (df["power"] + df["power"].shift(1)) / 2
    * df["time_gap"] / 3600000
)

df.loc[
    (df["time_gap"] <= 0) | (df["time_gap"] > 60),
    "energy_kwh"
] = float("nan")

# Convert timestamps to Indian Standard Time
df["timestamp"] = df["timestamp"].dt.tz_convert("Asia/Kolkata")

# Group energy consumption by hour
hourly = (
    df.set_index("timestamp")["energy_kwh"]
    .resample("h")
    .sum(min_count=1)
    .reset_index()
)

hourly.rename(
    columns={"energy_kwh": "energy_kwh"},
    inplace=True
)

output_file = os.path.join(
    output_folder,
    "academic_building_hourly.csv"
)

hourly.to_csv(output_file, index=False)

print("\nHourly dataset created!")
print("Total hourly records:", len(hourly))
print("\nFirst 5 records:")
print(hourly.head())

print("\nSaved to:", output_file)
