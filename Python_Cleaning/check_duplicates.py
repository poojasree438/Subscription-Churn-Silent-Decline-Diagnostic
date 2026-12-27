import pandas as pd

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_historical_cleaned.csv"

seen = set()
duplicate_count = 0

print("Checking duplicate records...", flush=True)

for chunk in pd.read_csv(file_path, chunksize=100000):

    duplicate_mask = chunk.duplicated(keep=False)

    for row in chunk.loc[~chunk.duplicated()].itertuples(index=False, name=None):
        if row in seen:
            duplicate_count += 1
        else:
            seen.add(row)

    duplicate_count += int(duplicate_mask.sum()) - int(chunk.duplicated(keep=False).sum())

print("Duplicate records:", duplicate_count)