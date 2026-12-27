import duckdb

input_file = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\user_logs_jan_feb_2017.csv"

output_file = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\jan_feb_customer_features.csv"

con = duckdb.connect()

con.execute("SET memory_limit = '4GB'")
con.execute("SET threads = 4")

print("Starting accurate customer aggregation...", flush=True)

con.execute(f"""
COPY (
    SELECT
        msno,
        EXTRACT(MONTH FROM date)::INTEGER AS month,
        COUNT(DISTINCT date) AS active_days,
        SUM(COALESCE(total_secs, 0)) / 3600.0 AS total_hours,
        SUM(num_unq) AS unique_songs
    FROM read_csv_auto('{input_file}')
    GROUP BY msno, month
)
TO '{output_file}'
(HEADER, DELIMITER ',');
""")

print("Accurate aggregation completed!")
print("Saved:", output_file)

con.close()