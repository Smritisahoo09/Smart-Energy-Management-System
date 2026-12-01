
import pandas as pd

file_path = "data/iiit_delhi/academic_building_cleaned.csv"

print("Loading cleaned dataset...")

df = pd.read_csv(file_path)

print("\nDataset shape:")
print(df.shape)

print("\nFirst 5 records:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nStatistical summary:")
print(df.describe())

print("\nDate range:")
print("Start:", df["timestamp"].iloc[0])
print("End:", df["timestamp"].iloc[-1])

print("\nVerification completed!")
