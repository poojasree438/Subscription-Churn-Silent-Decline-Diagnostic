import duckdb

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\customer_listening_decline.csv"

con = duckdb.connect()

result = con.execute("""
SELECT
    COUNT(*) AS total_customers,
    COUNT(*) FILTER (WHERE jan_hours = 0) AS zero_january_hours,
    COUNT(*) FILTER (WHERE feb_hours = 0) AS zero_february_hours,
    COUNT(*) FILTER (WHERE decline_percentage IS NULL) AS no_decline_baseline,
    COUNT(*) FILTER (WHERE decline_percentage > 0) AS declining_customers,
    COUNT(*) FILTER (WHERE decline_percentage < 0) AS increasing_customers
FROM read_csv_auto(?)
""", [file_path]).fetchdf()

print(result)

con.close()
