import duckdb

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\customer_listening_decline_v12.csv"

con = duckdb.connect()

result = con.execute("""
    SELECT
        consistent_decline_flag,
        COUNT(*) AS customer_count,
        ROUND(
            100.0 * COUNT(*) / SUM(COUNT(*)) OVER (),
            2
        ) AS customer_percentage
    FROM read_csv_auto(?)
    GROUP BY consistent_decline_flag
    ORDER BY consistent_decline_flag DESC
""", [file_path]).df()

print(result.to_string(index=False))

con.close()