
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "iiit_delhi" / "academic_building_hourly.csv"
OUTPUT_DIR = BASE_DIR / "data" / "iiit_delhi"

# CEA weighted-average grid emission factors
# Unit: kg CO2 per kWh
EMISSION_FACTORS = {
    2013: 0.774,  # FY 2013-14
    2014: 0.779,  # FY 2014-15
    2015: 0.774,  # FY 2015-16
    2016: 0.770,  # FY 2016-17
    2017: 0.754   # FY 2017-18
}

# Load hourly energy data
df = pd.read_csv(INPUT_FILE)
df["timestamp"] = pd.to_datetime(df["timestamp"])

# Financial year starts in April
df["financial_year"] = df["timestamp"].dt.year.where(
    df["timestamp"].dt.month >= 4,
    df["timestamp"].dt.year - 1
)

# Assign emission factor
df["emission_factor"] = df["financial_year"].map(
    EMISSION_FACTORS
)

# Calculate estimated carbon emissions
df["co2_kg"] = (
    df["energy_kwh"] * df["emission_factor"]
)

# Remove rows with missing energy
valid_df = df.dropna(subset=["energy_kwh"]).copy()

# Create daily report
valid_df["date"] = valid_df["timestamp"].dt.strftime("%Y-%m-%d")

daily = valid_df.groupby("date").agg(
    energy_kwh=("energy_kwh", "sum"),
    co2_kg=("co2_kg", "sum"),
    valid_hours=("energy_kwh", "count")
).reset_index()

# Create monthly report
valid_df["month"] = valid_df["timestamp"].dt.strftime("%Y-%m")

monthly = valid_df.groupby("month").agg(
    energy_kwh=("energy_kwh", "sum"),
    co2_kg=("co2_kg", "sum"),
    valid_hours=("energy_kwh", "count")
).reset_index()

# Save reports
daily.to_csv(
    OUTPUT_DIR / "academic_building_daily_carbon.csv",
    index=False
)

monthly.to_csv(
    OUTPUT_DIR / "academic_building_monthly_carbon.csv",
    index=False
)

print("Carbon emission reports created successfully!")

print("\nFirst 5 daily records:")
print(daily.head())

print("\nFirst 5 monthly records:")
print(monthly.head())

print("\nTotal estimated CO2 emissions:")
print(round(valid_df["co2_kg"].sum(), 2), "kg CO2")
