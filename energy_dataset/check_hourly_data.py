
import pandas as pd

file_path = "data/iiit_delhi/academic_building_hourly.csv"

df = pd.read_csv(file_path)

print("HOURLY DATASET CHECK")

print("\nTotal records:", len(df))

print("\nMissing values:")
print(df.isnull().sum())

print("\nEnergy statistics:")
print(df["energy_kwh"].describe())

print("\nZero energy records:")
print((df["energy_kwh"] == 0).sum())

print("\nNegative energy records:")
print((df["energy_kwh"] < 0).sum())

print("\nDate range:")
print("Start:", df["timestamp"].min())
print("End:", df["timestamp"].max())

print("\nVerification completed!")
