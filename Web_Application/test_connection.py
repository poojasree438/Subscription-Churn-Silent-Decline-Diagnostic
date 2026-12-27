
import pandas as pd
from data_loader import POWER_BI_DATA

total_rows = 0
missing_values = None
churn_counts = {0: 0, 1: 0}

for chunk in pd.read_csv(
    POWER_BI_DATA,
    chunksize=100000,
    low_memory=False
):
    total_rows += len(chunk)

    if missing_values is None:
        missing_values = pd.Series(0, index=chunk.columns)

    missing_values += chunk.isna().sum()

    counts = chunk["is_churn"].value_counts()
    for label, count in counts.items():
        if label in churn_counts:
            churn_counts[label] += int(count)

print("TOTAL ROWS:", total_rows)

print("\nMISSING VALUES:")
print(missing_values[missing_values > 0])

print("\nCHURN DISTRIBUTION:")
print(churn_counts)

print("\nDATASET QUALITY CHECK COMPLETED")
