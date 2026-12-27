SHOW TABLES;


DESCRIBE train;

DESCRIBE decline_features_v2;

DESCRIBE decline_features;

DESCRIBE master_dataset;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT msno) AS unique_customers,
    SUM(is_churn = 1) AS churned_customers,
    SUM(is_churn = 0) AS non_churned_customers
FROM master_dataset;


SHOW TABLES;

SELECT COUNT(*) AS total_rows
FROM customer_listening_decline_v12;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT msno) AS unique_customers
FROM customer_listening_decline_v12;

DESCRIBE customer_listening_decline_v12;

SELECT
    COUNT(*) AS matched_rows,
    COUNT(DISTINCT d.msno) AS matched_customers
FROM customer_listening_decline_v12 d
INNER JOIN master_dataset m
    ON d.msno = m.msno;

SELECT COUNT(*) AS customers_not_in_master
FROM customer_listening_decline_v12 d
LEFT JOIN master_dataset m
    ON d.msno = m.msno
WHERE m.msno IS NULL;

SELECT
    d.consistent_decline_flag,
    COUNT(*) AS total_customers,
    SUM(m.is_churn) AS churned_customers,
    ROUND(AVG(m.is_churn) * 100, 2) AS churn_rate_percentage
FROM customer_listening_decline_v12 d
INNER JOIN master_dataset m
    ON d.msno = m.msno
GROUP BY d.consistent_decline_flag;


SELECT
    d.listening_trend,
    COUNT(*) AS total_customers,
    SUM(m.is_churn) AS churned_customers,
    ROUND(AVG(m.is_churn) * 100, 2) AS churn_rate
FROM customer_listening_decline_v12 d
INNER JOIN master_dataset m
    ON d.msno = m.msno
GROUP BY d.listening_trend
ORDER BY churn_rate DESC;


SELECT
    d.daily_hours_trend,
    COUNT(*) AS total_customers,
    SUM(m.is_churn) AS churned_customers,
    ROUND(AVG(m.is_churn) * 100, 2) AS churn_rate
FROM customer_listening_decline_v12 d
INNER JOIN master_dataset m
    ON d.msno = m.msno
GROUP BY d.daily_hours_trend
ORDER BY churn_rate DESC;