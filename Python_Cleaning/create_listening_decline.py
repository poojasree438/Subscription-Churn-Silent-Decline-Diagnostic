import duckdb

input_file = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\jan_feb_customer_features.csv"

output_file = r"C:\Data_Projects\Subscription_Churn_Analysis\Python_Cleaning\customer_listening_decline.csv"

con = duckdb.connect()

print("Creating customer-level listening comparison...", flush=True)

con.execute("""
COPY (
    SELECT
        msno,

        SUM(CASE WHEN month = 1 THEN active_days ELSE 0 END)
            AS jan_active_days,

        SUM(CASE WHEN month = 2 THEN active_days ELSE 0 END)
            AS feb_active_days,

        SUM(CASE WHEN month = 1 THEN total_hours ELSE 0 END)
            AS jan_hours,

        SUM(CASE WHEN month = 2 THEN total_hours ELSE 0 END)
            AS feb_hours,

        SUM(CASE WHEN month = 1 THEN unique_songs ELSE 0 END)
            AS jan_unique_songs,

        SUM(CASE WHEN month = 2 THEN unique_songs ELSE 0 END)
            AS feb_unique_songs,

        CASE
            WHEN SUM(CASE WHEN month = 1 THEN total_hours ELSE 0 END) > 0
            THEN
                (
                    SUM(CASE WHEN month = 1 THEN total_hours ELSE 0 END)
                    -
                    SUM(CASE WHEN month = 2 THEN total_hours ELSE 0 END)
                )
                /
                SUM(CASE WHEN month = 1 THEN total_hours ELSE 0 END)
                * 100
            ELSE NULL
        END AS decline_percentage

    FROM read_csv_auto(?)

    GROUP BY msno
)
TO ?
(HEADER, DELIMITER ',')
""", [input_file, output_file])

print("Customer-level comparison completed!")

con.close()