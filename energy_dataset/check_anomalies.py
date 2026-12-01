
import pandas as pd

file_path = "data/iiit_delhi/academic_building_cleaned.csv"

df = pd.read_csv(file_path)

print("POWER CHECK")
print("Zero power:", (df["power"] == 0).sum())
print("Negative power:", (df["power"] < 0).sum())

print("\nVOLTAGE CHECK")
print("Zero voltage:", (df["voltage"] == 0).sum())

print("\nFREQUENCY CHECK")
print("Zero frequency:", (df["frequency"] == 0).sum())

print("\nPOWER FACTOR CHECK")
print("Power factor <= 0:", (df["power_factor"] <= 0).sum())
print("Power factor > 1:", (df["power_factor"] > 1).sum())
print("Power factor = -0.999:", (df["power_factor"] == -0.999).sum())

print("\nSAMPLE UNUSUAL RECORDS")
unusual = df[
    (df["voltage"] == 0) |
    (df["frequency"] == 0) |
    (df["power_factor"] <= 0) |
    (df["power_factor"] > 1) |
    (df["power"] < 0)
]

print(unusual.head(15).to_string(index=False))

print("\nTotal unusual records:", len(unusual))
