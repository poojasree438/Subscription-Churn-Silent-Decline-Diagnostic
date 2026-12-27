import pandas as pd

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_historical_cleaned.csv"

negative_counts = None

print("Checking negative values...", flush=True)

for chunk in pd.read_csv(file_path, chunksize=100000):

    numeric = chunk.select_dtypes(include="number")
    current = (numeric < 0).sum()

    if negative_counts is None:
        negative_counts = current
    else:
        negative_counts += current

print("\nNegative values in the complete dataset:")
print(negative_counts)

print("\nCheck completed!")