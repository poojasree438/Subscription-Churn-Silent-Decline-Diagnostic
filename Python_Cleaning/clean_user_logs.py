
import pandas as pd
from pathlib import Path

# 1. Input file path
input_file = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Dataset\user_logs_v2.csv\data\churn_comp_refresh\user_logs_v2.csv"
)

# 2. Output folder
output_folder = Path(
    r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning"
)

output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "user_logs_cleaned.csv"

# 3. Check whether the file exists
if not input_file.exists():
    raise FileNotFoundError(f"File not found: {input_file}")

print("Reading user logs dataset...")

# 4. Process data in batches
total_rows = 0
first_chunk = True

for chunk in pd.read_csv(input_file, chunksize=100000):

    # Remove exact duplicate rows within each batch
    chunk = chunk.drop_duplicates()

    # Remove rows with missing user IDs
    if "msno" in chunk.columns:
        chunk = chunk.dropna(subset=["msno"])

    # Convert date column if present
    if "date" in chunk.columns:
        chunk["date"] = pd.to_datetime(
            chunk["date"].astype(str),
            format="%Y%m%d",
            errors="coerce"
        )

    # Replace negative numeric values with missing values
    numeric_columns = chunk.select_dtypes(include="number").columns

    for col in numeric_columns:
        chunk.loc[chunk[col] < 0, col] = pd.NA

    # Save each cleaned batch
    chunk.to_csv(
        output_file,
        mode="w" if first_chunk else "a",
        header=first_chunk,
        index=False
    )

    total_rows += len(chunk)
    first_chunk = False

    print("Processed rows:", total_rows)

# 5. Final result
print("\nCleaning completed!")
print("Total cleaned rows:", total_rows)
print("Output file:", output_file)
