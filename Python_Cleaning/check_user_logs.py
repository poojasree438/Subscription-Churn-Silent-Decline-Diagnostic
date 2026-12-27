import pandas as pd

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_cleaned.csv"

df = pd.read_csv(file_path, nrows=5)

print("Column names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df)