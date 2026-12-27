import pandas as pd

input_file = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_jan_feb_2017.csv"

output_file = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\jan_feb_customer_features.csv"

monthly_features = []

print("Aggregating customer listening activity...", flush=True)

for chunk in pd.read_csv(input_file, chunksize=100000):

    chunk["date"] = pd.to_datetime(chunk["date"])

    chunk["month"] = chunk["date"].dt.month

    grouped = chunk.groupby(["msno", "month"]).agg(
        active_days=("date", "nunique"),
        total_hours=("total_secs", lambda x: x.sum() / 3600),
        unique_songs=("num_unq", "sum")
    ).reset_index()

    monthly_features.append(grouped)

print("Combining monthly results...", flush=True)

result = pd.concat(monthly_features)

result = result.groupby(["msno", "month"]).agg(
    active_days=("active_days", "sum"),
    total_hours=("total_hours", "sum"),
    unique_songs=("unique_songs", "sum")
).reset_index()

result.to_csv(output_file, index=False)

print("Aggregation completed!")
print("Customer-month records:", len(result))
print("Saved:", output_file)