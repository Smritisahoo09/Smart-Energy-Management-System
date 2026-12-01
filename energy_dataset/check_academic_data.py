
import csv
import os

file_path = "energy_dataset/energy_dataset/acad_build_mains.csv"

print("ACADEMIC BUILDING DATA INSPECTION")
print("=" * 50)

if not os.path.exists(file_path):
    print("File not found!")
else:
    print("File size:", round(os.path.getsize(file_path) / (1024 * 1024), 2), "MB")

    with open(file_path, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.reader(file)

        print("\nCOLUMN NAMES:")
        headers = next(reader)
        print(headers)

        print("\nFIRST 5 RECORDS:")
        for i, row in enumerate(reader):
            print(row)
            if i == 4:
                break
