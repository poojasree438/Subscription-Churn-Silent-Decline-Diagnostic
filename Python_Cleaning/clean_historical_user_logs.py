import pandas as pd
from pathlib import Path

# 1. Original historical user logs
input_file = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Dataset\user_logs.csv\user_logs.csv"
)

# 2. Separate output file
output_file = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_historical_cleaned.csv"
)

if not input_file.is_file():
    raise FileNotFoundError(f"CSV file not found: {input_file}")

print("Starting cleaning...", flush=True)

total_rows = 0
first_chunk = True

# 3. Clean and save one batch at a time
for chunk in pd.read_csv(
    input_file, chunksize=100000, dtype={"msno": str}
):
    chunk = chunk.drop_duplicates()
    chunk = chunk.dropna(subset=["msno"])

    if "date" in chunk.columns:
        chunk["date"] = pd.to_datetime(
            chunk["date"].astype(str),
            format="%Y%m%d",
            errors="coerce"
        )

    for col in chunk.select_dtypes(include="number").columns:
        chunk.loc[chunk[col] < 0, col] = pd.NA

    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    total_rows += len(chunk)
    first_chunk = False
    print(f"Processed rows: {total_rows:,}", flush=True)

print("\nCleaning completed!")
print("Total cleaned rows:", total_rows)
print("Saved at:", output_file)