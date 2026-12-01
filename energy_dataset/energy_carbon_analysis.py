
import pandas as pd
import os

input_file = "data/iiit_delhi/academic_building_hourly.csv"
output_folder = "data/iiit_delhi"

print("Loading hourly energy dataset...")

df = pd.read_csv(input_file)

df["timestamp"] = pd.to_datetime(df["timestamp"])

# Sort records by timestamp
df = df.sort_values("timestamp")

# Daily energy summary
daily = (
    df.set_index("timestamp")
    .resample("D")
    .agg(
        energy_kwh=("energy_kwh",
                    lambda x: x.sum(min_count=1)),
        valid_hours=("energy_kwh", "count"),
        total_hours=("energy_kwh", "size")
    )
    .reset_index()
)

# Monthly energy summary
monthly = (
    df.set_index("timestamp")
    .resample("ME")
    .agg(
        energy_kwh=("energy_kwh",
                    lambda x: x.sum(min_count=1)),
        valid_hours=("energy_kwh", "count"),
        total_hours=("energy_kwh", "size")
    )
    .reset_index()
)

os.makedirs(output_folder, exist_ok=True)

daily.to_csv(
    os.path.join(output_folder, "daily_energy.csv"),
    index=False
)

monthly.to_csv(
    os.path.join(output_folder, "monthly_energy.csv"),
    index=False
)

print("\nDaily energy report created!")
print("Daily records:", len(daily))

print("\nMonthly energy report created!")
print("Monthly records:", len(monthly))

print("\nFirst 5 daily records:")
print(daily.head())

print("\nFirst 5 monthly records:")
print(monthly.head())

print("\nSaved both reports successfully!")
