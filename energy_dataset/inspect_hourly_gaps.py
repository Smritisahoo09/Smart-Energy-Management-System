
import pandas as pd

file_path = "data/iiit_delhi/academic_building_hourly.csv"

df = pd.read_csv(file_path)
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Missing energy records
missing = df[df["energy_kwh"].isna()]

# Zero energy records
zero = df[df["energy_kwh"] == 0]

print("MISSING ENERGY RECORDS:", len(missing))
print("\nFirst 20 missing records:")
print(missing.head(20).to_string(index=False))

print("\nZERO ENERGY RECORDS:", len(zero))
print("\nFirst 20 zero records:")
print(zero.head(20).to_string(index=False))

# Find consecutive missing hours
df["is_missing"] = df["energy_kwh"].isna()
groups = df["is_missing"].ne(df["is_missing"].shift()).cumsum()

missing_groups = (
    df[df["is_missing"]]
    .groupby(groups)
    .agg(
        start=("timestamp", "min"),
        end=("timestamp", "max"),
        hours=("timestamp", "count")
    )
)

print("\nLongest missing periods:")
print(
    missing_groups
    .sort_values("hours", ascending=False)
    .head(10)
    .to_string(index=False)
)
