
import os

folder = "energy_dataset/energy_dataset"

print("\nIIIT DELHI DATASET FILES")
print("=" * 50)

if not os.path.exists(folder):
    print("Dataset folder not found:", folder)
else:
    for root, dirs, files in os.walk(folder):
        for file in files:
            path = os.path.join(root, file)
            size_mb = os.path.getsize(path) / (1024 * 1024)

            print(f"File: {file}")
            print(f"Size: {size_mb:.2f} MB")
            print(f"Location: {path}")
            print("-" * 40)
