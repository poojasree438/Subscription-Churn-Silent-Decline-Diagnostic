import pandas as pd

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_historical_cleaned.csv"

missing_counts = None

print("Checking missing values in batches...", flush=True)

for chunk in pd.read_csv(file_path, chunksize=100000):

    current_missing = chunk.isnull().sum()

    if missing_counts is None:
        missing_counts = current_missing
    else:
        missing_counts += current_missing

print("\nMissing values in the complete dataset:")
print(missing_counts)

print("\nCheck completed!")
