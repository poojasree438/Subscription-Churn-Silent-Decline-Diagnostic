import duckdb

file_path = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\jan_feb_customer_features.csv"

con = duckdb.connect()

result = con.execute("""
    SELECT
        COUNT(*) AS total_records,
        COUNT(DISTINCT msno) AS unique_customers,
        MIN(month) AS first_month,
        MAX(month) AS last_month
    FROM read_csv_auto(?)
""", [file_path]).fetchall()

print("Total records:", result[0][0])
print("Unique customers:", result[0][1])
print("First month:", result[0][2])
print("Last month:", result[0][3])

con.close()