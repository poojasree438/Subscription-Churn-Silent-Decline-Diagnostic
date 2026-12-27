import duckdb

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\customer_listening_decline.csv"

con = duckdb.connect()

result = con.execute("""
SELECT
    COUNT(*) FILTER (WHERE decline_percentage >= 25) AS decline_25_plus,
    COUNT(*) FILTER (WHERE decline_percentage >= 50) AS decline_50_plus,
    COUNT(*) FILTER (WHERE decline_percentage >= 75) AS decline_75_plus,
    COUNT(*) FILTER (WHERE decline_percentage >= 90) AS decline_90_plus,
    ROUND(AVG(decline_percentage), 2) AS average_decline_percentage
FROM read_csv_auto(?)
WHERE decline_percentage IS NOT NULL
""", [file_path]).fetchdf()

print(result)

con.close()