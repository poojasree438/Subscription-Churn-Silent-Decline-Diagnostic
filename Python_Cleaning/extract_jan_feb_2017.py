import pandas as pd
from pathlib import Path

input_file = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_historical_cleaned.csv"
)

output_file = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_jan_feb_2017.csv"
)

first_chunk = True
total_rows = 0

print("Extracting January and February 2017 logs...", flush=True)

for chunk in pd.read_csv(input_file, chunksize=100000):

    chunk["date"] = chunk["date"].astype(str)

    filtered = chunk[
        chunk["date"].between("2017-01-01", "2017-02-28")
    ]

    if not filtered.empty:
        filtered.to_csv(
            output_file,
            mode="w" if first_chunk else "a",
            header=first_chunk,
            index=False
        )

        total_rows += len(filtered)
        first_chunk = False

    print(f"Rows extracted: {total_rows:,}", flush=True)

print("\nExtraction completed!")
print("Total rows:", total_rows)
print("Output:", output_file)