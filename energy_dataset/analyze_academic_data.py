
import csv
import os
from datetime import datetime, timezone
from collections import Counter

file_path = "energy_dataset/energy_dataset/acad_build_mains.csv"

total_rows = 0
missing = Counter()
intervals = Counter()
previous_timestamp = None
timestamps_seen = set()

first_timestamp = None
last_timestamp = None

print("ACADEMIC BUILDING DATA ANALYSIS")
print("=" * 50)

with open(file_path, "r", encoding="utf-8-sig", newline="") as file:

    reader = csv.DictReader(file)

    columns = reader.fieldnames
    print("Columns:", columns)

    for row in reader:
        total_rows += 1

        for column in columns:
            if not row[column] or row[column].strip().upper() in ["NA", "NAN"]:
                missing[column] += 1

        try:
            timestamp = int(row["timestamp"])

            if first_timestamp is None:
                first_timestamp = timestamp

            last_timestamp = timestamp

            if previous_timestamp is not None:
                intervals[timestamp - previous_timestamp] += 1

            timestamps_seen.add(timestamp)
            previous_timestamp = timestamp

        except (ValueError, TypeError):
            pass

print("\nTOTAL RECORDS:", total_rows)

print("\nMISSING VALUES:")
for column in columns:
    print(column, ":", missing[column])

print("\nDUPLICATE TIMESTAMPS:",
      total_rows - len(timestamps_seen))

print("\nSTART DATE (UTC):")
if first_timestamp is not None:
    print(datetime.fromtimestamp(
        first_timestamp, timezone.utc
    ))

print("\nEND DATE (UTC):")
if last_timestamp is not None:
    print(datetime.fromtimestamp(
        last_timestamp, timezone.utc
    ))

print("\nMOST COMMON TIME INTERVALS:")
for seconds, count in intervals.most_common(5):
    print(seconds, "seconds:", count, "occurrences")

print("\nANALYSIS COMPLETED!")
