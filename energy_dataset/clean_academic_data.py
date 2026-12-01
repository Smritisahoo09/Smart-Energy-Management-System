
import pandas as pd
import os

input_file = (
    "energy_dataset/energy_dataset/acad_build_mains.csv"
)

output_folder = "data/iiit_delhi"
os.makedirs(output_folder, exist_ok=True)

print("Loading Academic Building dataset...")

df = pd.read_csv(input_file)

print("Original records:", len(df))

# Convert UNIX timestamp to Indian Standard Time
df["timestamp"] = pd.to_datetime(
    df["timestamp"],
    unit="s",
    utc=True
).dt.tz_convert("Asia/Kolkata")

# Convert measurement columns to numeric
columns = [
    "power", "current", "voltage",
    "frequency", "power_factor"
]

for column in columns:
    df[column] = pd.to_numeric(
        df[column], errors="coerce"
    )

# Sort by timestamp
df = df.sort_values("timestamp")

# Remove duplicate timestamps
df = df.drop_duplicates(
    subset="timestamp",
    keep="first"
)

# Remove records without valid power
df = df.dropna(subset=["power"])

# Keep valid power readings
df = df[df["power"] >= 0].copy()

# Save cleaned dataset
output_file = os.path.join(
    output_folder,
    "academic_building_cleaned.csv"
)

df.to_csv(output_file, index=False)

print("\nCleaning completed!")
print("Remaining records:", len(df))
print("Missing values after cleaning:")
print(df.isnull().sum())
print("\nSaved to:", output_file)
