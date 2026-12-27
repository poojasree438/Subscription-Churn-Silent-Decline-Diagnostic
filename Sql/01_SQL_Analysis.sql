use subscription_churn;

SELECT
    COUNT(*) AS total_rows,
    SUM(CASE WHEN msno IS NULL THEN 1 ELSE 0 END) AS missing_msno,
    SUM(CASE WHEN city IS NULL THEN 1 ELSE 0 END) AS missing_city,
    SUM(CASE WHEN bd IS NULL THEN 1 ELSE 0 END) AS missing_age,
    SUM(CASE WHEN gender IS NULL THEN 1 ELSE 0 END) AS missing_gender,
    SUM(CASE WHEN registered_via IS NULL THEN 1 ELSE 0 END) AS missing_registered_via
FROM members;

SELECT
    COUNT(*) AS total_rows,
    COUNT(DISTINCT msno) AS unique_customers
FROM members;

SELECT COUNT(*) AS duplicate_rows
FROM (
    SELECT msno
    FROM members
    GROUP BY msno
    HAVING COUNT(*) > 1
) AS duplicates;

SELECT
    MIN(bd) AS minimum_age,
    MAX(bd) AS maximum_age,
    AVG(bd) AS average_age
FROM members
WHERE bd > 0;

SELECT COUNT(*) AS invalid_age_records
FROM members
WHERE bd < 0 OR bd = 0 OR bd > 100;

SELECT bd, COUNT(*) AS customer_count
FROM members
GROUP BY bd
ORDER BY bd;

SELECT gender, COUNT(*) AS customer_count
FROM members
GROUP BY gender;

SELECT city, COUNT(*) AS customer_count
FROM members
GROUP BY city
ORDER BY customer_count DESC
LIMIT 10;

SELECT registered_via, COUNT(*) AS customer_count
FROM members
GROUP BY registered_via
ORDER BY customer_count DESC;


DESCRIBE train;

SELECT COUNT(*) AS total_records
FROM train;

SELECT
    is_churn,
    COUNT(*) AS customer_count
FROM train
GROUP BY is_churn;


SELECT
    COUNT(*) AS total_records,
    SUM(CASE WHEN msno IS NULL THEN 1 ELSE 0 END) AS missing_msno,
    SUM(CASE WHEN is_churn IS NULL THEN 1 ELSE 0 END) AS missing_churn
FROM train;


SELECT
    COUNT(*) AS total_records,
    COUNT(DISTINCT msno) AS unique_customers
FROM train;

DESCRIBE transactions;

SELECT COUNT(*) AS total_transactions
FROM transactions;


SELECT
    SUM(msno IS NULL) AS missing_msno,
    SUM(payment_method_id IS NULL) AS missing_payment_method,
    SUM(payment_plan_days IS NULL) AS missing_plan_days,
    SUM(plan_list_price IS NULL) AS missing_plan_price,
    SUM(actual_amount_paid IS NULL) AS missing_amount_paid,
    SUM(transaction_date IS NULL) AS missing_transaction_date,
    SUM(membership_expire_date IS NULL) AS missing_expiry_date
FROM transactions;

SELECT
    payment_method_id,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY payment_method_id
ORDER BY transaction_count DESC;


SELECT
    is_auto_renew,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY is_auto_renew;



SELECT is_cancel,
       COUNT(*) AS transaction_count
FROM transactions
GROUP BY is_cancel;

SELECT AVG(actual_amount_paid) AS average_payment
FROM transactions;

SELECT payment_plan_days,
       COUNT(*) AS transaction_count
FROM transactions
GROUP BY payment_plan_days
ORDER BY transaction_count DESC;

SELECT
    AVG(plan_list_price) AS average_plan_price,
    AVG(actual_amount_paid) AS average_amount_paid
FROM transactions;


SELECT
    is_auto_renew,
    is_cancel,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY is_auto_renew, is_cancel
ORDER BY is_auto_renew, is_cancel;


DESCRIBE user_logs;

SELECT COUNT(*) AS total_records
FROM user_logs;

SELECT COUNT(DISTINCT msno) AS unique_listeners
FROM user_logs;


SELECT AVG(total_secs) / 60 AS average_listening_minutes
FROM user_logs;


SELECT AVG(num_100) AS average_completed_songs
FROM user_logs;


SELECT
    MIN(`date`) AS first_date,
    MAX(`date`) AS last_date
FROM user_logs;


SELECT
    msno,
    SUM(total_secs) / 3600 AS total_listening_hours
FROM user_logs
GROUP BY msno
LIMIT 10;


SELECT
    msno,
    COUNT(DISTINCT `date`) AS active_days
FROM user_logs
GROUP BY msno
LIMIT 10;

SELECT
    msno,
    COUNT(DISTINCT `date`) AS active_days
FROM user_logs
GROUP BY msno
HAVING COUNT(DISTINCT `date`) <= 3
LIMIT 10;

SELECT
    msno,
    AVG(total_secs) / 60 AS average_minutes
FROM user_logs
GROUP BY msno
LIMIT 10;

SELECT MAX(`date`) AS latest_date
FROM user_logs;


SELECT msno,
       SUM(total_secs)/3600 AS recent_hours
FROM user_logs
WHERE `date` > (
    SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
    FROM user_logs
)
GROUP BY msno;



SELECT msno,
       SUM(total_secs)/3600 AS previous_hours
FROM user_logs
WHERE `date` <= (
    SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
    FROM user_logs
)
AND `date` > (
    SELECT DATE_SUB(MAX(`date`), INTERVAL 60 DAY)
    FROM user_logs
)
GROUP BY msno;




WITH activity AS (
    SELECT msno,
        SUM(CASE WHEN `date` > (
            SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
            FROM user_logs
        ) THEN total_secs ELSE 0 END) AS recent_secs,
        --SUM(CASE WHEN `date` <= (
            SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
            FROM user_logs
        ) THEN total_secs ELSE 0 END) AS previous_secs
    FROM user_logs
    WHERE `date` > (
        SELECT DATE_SUB(MAX(`date`), INTERVAL 60 DAY)
        FROM user_logs
    )
    GROUP BY msno
)
SELECT *
FROM activity
WHERE recent_secs < previous_secs
LIMIT 100;


WITH activity AS (
    SELECT msno,
        SUM(CASE WHEN `date` > (
            SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
            FROM user_logs
        ) THEN total_secs ELSE 0 END) AS recent_secs,
        SUM(CASE WHEN `date` <= (
            SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
            FROM user_logs
        ) THEN total_secs ELSE 0 END) AS previous_secs
    FROM user_logs
    WHERE `date` > (
        SELECT DATE_SUB(MAX(`date`), INTERVAL 60 DAY)
        FROM user_logs
    )
    GROUP BY msno
)
SELECT *,
    ROUND((previous_secs - recent_secs)
    / previous_secs * 100, 2) AS decline_percentage
FROM activity
WHERE previous_secs > 0
AND recent_secs < previous_secs * 0.5
LIMIT 100;



SELECT m.msno,
       m.city,
       m.bd,
       m.gender,
       t.is_churn
FROM members m
JOIN train t
ON m.msno = t.msno
LIMIT 100;


SELECT m.gender,
       COUNT(*) AS total_customers,
       SUM(t.is_churn) AS churn_customers
FROM members m
JOIN train t
ON m.msno = t.msno
GROUP BY m.gender;

SELECT m.city,
       COUNT(*) AS total_customers,
       SUM(t.is_churn) AS churn_customers
FROM members m
JOIN train t
ON m.msno = t.msno
GROUP BY m.city
ORDER BY churn_customers DESC;

SELECT
    CASE
        WHEN m.bd BETWEEN 1 AND 18 THEN 'Under 19'
        WHEN m.bd BETWEEN 19 AND 25 THEN '19-25'
        WHEN m.bd BETWEEN 26 AND 35 THEN '26-35'
        WHEN m.bd BETWEEN 36 AND 50 THEN '36-50'
        WHEN m.bd BETWEEN 51 AND 100 THEN '51+'
        ELSE 'Unknown'
    END AS age_group,
    COUNT(*) AS total_customers,
    SUM(t.is_churn) AS churn_customers
FROM members m
JOIN train t
ON m.msno = t.msno
GROUP BY age_group;

SELECT COUNT(*) AS total_customers,
       SUM(is_churn) AS churn_customers,
       ROUND(AVG(is_churn) * 100, 2) AS churn_percentage
FROM train;


SELECT *
FROM transactions
LIMIT 10;

SELECT msno,
       COUNT(*) AS total_transactions
FROM transactions
GROUP BY msno
LIMIT 100;

SELECT msno,
       SUM(actual_amount_paid) AS total_spending
FROM transactions
GROUP BY msno
LIMIT 100;


SELECT msno,
       SUM(is_cancel) AS total_cancellations
FROM transactions
GROUP BY msno
LIMIT 100;


SELECT msno,
       AVG(payment_plan_days) AS avg_plan_days
FROM transactions
GROUP BY msno
LIMIT 100;


CREATE VIEW listening_features AS
SELECT msno,
       COUNT(DISTINCT `date`) AS active_days,
       SUM(total_secs)/3600 AS total_hours,
       SUM(num_unq) AS total_unique_songs
FROM user_logs
GROUP BY msno;

CREATE VIEW transaction_features AS
SELECT msno,
       COUNT(*) AS total_transactions,
       SUM(actual_amount_paid) AS total_spending,
       SUM(is_cancel) AS total_cancellations,
       AVG(payment_plan_days) AS avg_plan_days
FROM transactions
GROUP BY msno;


CREATE VIEW master_dataset AS
SELECT t.msno,
       m.city,
       m.bd,
       m.gender,
       t.is_churn,
       l.active_days,
       l.total_hours,
       l.total_unique_songs,
       f.total_transactions,
       f.total_spending,
       f.total_cancellations,
       f.avg_plan_days
FROM train t
LEFT JOIN members m ON t.msno = m.msno
LEFT JOIN listening_features l ON t.msno = l.msno
LEFT JOIN transaction_features f ON t.msno = f.msno;



SELECT *
FROM master_dataset
LIMIT 100;

SELECT COUNT(*) AS total_customers
FROM master_dataset;

SELECT
    SUM(city IS NULL) AS missing_city,
    SUM(bd IS NULL) AS missing_age,
    SUM(gender IS NULL) AS missing_gender
FROM master_dataset;

SELECT
    SUM(active_days IS NULL) AS missing_active_days,
    SUM(total_hours IS NULL) AS missing_hours,
    SUM(total_unique_songs IS NULL) AS missing_songs
FROM master_dataset;

SELECT
    SUM(total_transactions IS NULL) AS missing_transactions,
    SUM(total_spending IS NULL) AS missing_spending,
    SUM(total_cancellations IS NULL) AS missing_cancellations,
    SUM(avg_plan_days IS NULL) AS missing_plan_days
FROM master_dataset;

SELECT
    SUM(is_churn IS NULL) AS missing_churn,
    SUM(is_churn = 0) AS non_churn,
    SUM(is_churn = 1) AS churn
FROM master_dataset;

SELECT *
FROM master_dataset
WHERE total_hours IS NULL
LIMIT 100;

SELECT msno,
       CASE
           WHEN bd BETWEEN 1 AND 100 THEN bd
           ELSE NULL
       END AS cleaned_age
FROM master_dataset
LIMIT 100;

SELECT msno,
       COALESCE(active_days, 0) AS active_days,
       COALESCE(total_hours, 0) AS total_hours,
       COALESCE(total_unique_songs, 0) AS total_unique_songs
FROM master_dataset
LIMIT 100;

SELECT msno,
       COALESCE(total_transactions, 0) AS total_transactions,
       COALESCE(total_spending, 0) AS total_spending,
       COALESCE(total_cancellations, 0) AS total_cancellations,
       avg_plan_days
FROM master_dataset
LIMIT 100;

SELECT msno,
       COALESCE(NULLIF(TRIM(gender), ''), 'Unknown') AS gender
FROM master_dataset
LIMIT 100;

SELECT
    CASE
        WHEN bd BETWEEN 1 AND 100 THEN 'Valid'
        ELSE 'Unknown'
    END AS age_status,
    COUNT(*) AS customer_count
FROM master_dataset
GROUP BY age_status;

SELECT MIN(`date`) AS first_date,
       MAX(`date`) AS last_date
FROM user_logs;

SELECT msno,
       SUM(total_secs)/3600 AS recent_hours
FROM user_logs
WHERE `date` > (
    SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
    FROM user_logs
)
GROUP BY msno;

SELECT msno,
       SUM(total_secs)/3600 AS previous_hours
FROM user_logs
WHERE `date` <= (
    SELECT DATE_SUB(MAX(`date`), INTERVAL 30 DAY)
    FROM user_logs
)
AND `date` > (
    SELECT DATE_SUB(MAX(`date`), INTERVAL 60 DAY)
    FROM user_logs
)
GROUP BY msno;

WITH activity AS (
    SELECT msno,
        SUM(CASE WHEN `date` > DATE_SUB(
            (SELECT MAX(`date`) FROM user_logs),
            INTERVAL 30 DAY
        ) THEN total_secs ELSE 0 END) AS recent_secs,
        SUM(CASE WHEN `date` <= DATE_SUB(
            (SELECT MAX(`date`) FROM user_logs),
            INTERVAL 30 DAY
        ) THEN total_secs ELSE 0 END) AS previous_secs
    FROM user_logs
    WHERE `date` > DATE_SUB(
        (SELECT MAX(`date`) FROM user_logs),
        INTERVAL 60 DAY
    )
    GROUP BY msno
)
SELECT msno,
       recent_secs/3600 AS recent_hours,
       previous_secs/3600 AS previous_hours,
       ROUND(
           (previous_secs - recent_secs)
           / NULLIF(previous_secs, 0) * 100, 2
       ) AS decline_percentage
FROM activity
WHERE previous_secs > 0
LIMIT 100;

WITH activity AS (
    SELECT msno,
        SUM(CASE WHEN `date` > DATE_SUB(
            (SELECT MAX(`date`) FROM user_logs),
            INTERVAL 30 DAY
        ) THEN total_secs ELSE 0 END) AS recent_secs,
        SUM(CASE WHEN `date` <= DATE_SUB(
            (SELECT MAX(`date`) FROM user_logs),
            INTERVAL 30 DAY
        ) THEN total_secs ELSE 0 END) AS previous_secs
    FROM user_logs
    WHERE `date` > DATE_SUB(
        (SELECT MAX(`date`) FROM user_logs),
        INTERVAL 60 DAY
    )
    GROUP BY msno
)
SELECT msno,
       recent_secs/3600 AS recent_hours,
       previous_secs/3600 AS previous_hours,
       ROUND(
           (previous_secs - recent_secs)
           / NULLIF(previous_secs, 0) * 100, 2
       ) AS decline_percentage
FROM activity
WHERE previous_secs > 0
AND recent_secs < previous_secs * 0.5
LIMIT 100;

CREATE VIEW decline_features AS
SELECT
    u.msno,
    SUM(CASE
        WHEN u.`date` > DATE_SUB(d.latest_date, INTERVAL 30 DAY)
        THEN u.total_secs ELSE 0
    END) / 3600 AS recent_hours,
    SUM(CASE
        WHEN u.`date` <= DATE_SUB(d.latest_date, INTERVAL 30 DAY)
        THEN u.total_secs ELSE 0
    END) / 3600 AS previous_hours
  FROM user_logs u
CROSS JOIN (
    SELECT MAX(`date`) AS latest_date
    FROM user_logs
) d
WHERE u.`date` > DATE_SUB(d.latest_date, INTERVAL 60 DAY)
GROUP BY u.msno;

CREATE VIEW final_analysis AS
SELECT
    m.*,
    d.recent_hours,
    d.previous_hours,
    CASE
        WHEN d.previous_hours > 0 THEN
            ROUND(
                (d.previous_hours - d.recent_hours)
                / d.previous_hours * 100, 2
            )
        ELSE NULL
    END AS decline_percentage
FROM master_dataset m
LEFT JOIN decline_features d
ON m.msno = d.msno;

SELECT *
FROM final_analysis
LIMIT 100;

SELECT COUNT(*) AS total_customers
FROM final_analysis;

SELECT msno,
       recent_hours,
       previous_hours,
       decline_percentage,
       is_churn
FROM final_analysis
WHERE decline_percentage > 50
LIMIT 100;

SELECT COUNT(*) AS total_rows,
       COUNT(DISTINCT msno) AS unique_customers
FROM final_analysis;

SELECT is_churn,
       COUNT(*) AS customer_count
FROM final_analysis
GROUP BY is_churn;

SELECT
    SUM(recent_hours IS NULL) AS missing_recent,
    SUM(previous_hours IS NULL) AS missing_previous,
    SUM(decline_percentage IS NULL) AS missing_decline
FROM final_analysis;

SELECT
    CASE
        WHEN decline_percentage IS NULL THEN 'Unknown'
        WHEN decline_percentage > 50 THEN 'High Decline'
        WHEN decline_percentage > 0 THEN 'Low Decline'
        ELSE 'Stable or Increasing'
    END AS activity_status,
    COUNT(*) AS customers
FROM final_analysis
GROUP BY activity_status;


SELECT
    CASE
        WHEN decline_percentage IS NULL THEN 'Unknown'
        WHEN decline_percentage > 50 THEN 'High Decline'
        WHEN decline_percentage > 0 THEN 'Low Decline'
        ELSE 'Stable or Increasing'
    END AS activity_status,
    COUNT(*) AS total_customers,
    ROUND(AVG(is_churn) * 100, 2) AS churn_rate
FROM final_analysis
GROUP BY activity_status;


SELECT MIN(`date`) AS first_date,
       MAX(`date`) AS last_date
FROM user_logs;

SELECT MIN(transaction_date) AS first_transaction,
       MAX(transaction_date) AS last_transaction
FROM transactions;


SELECT MIN(membership_expire_date) AS earliest_expiry,
       MAX(membership_expire_date) AS latest_expiry
FROM transactions;


SELECT `date`,
       COUNT(*) AS total_records
FROM user_logs
GROUP BY `date`
ORDER BY `date`;


SELECT msno,
    SUM(CASE
        WHEN `date` BETWEEN '2017-03-01' AND '2017-03-15'
        THEN total_secs ELSE 0
    END) / 3600 AS previous_hours,
    SUM(CASE
        WHEN `date` BETWEEN '2017-03-16' AND '2017-03-30'
        THEN total_secs ELSE 0
    END) / 3600 AS recent_hours
FROM user_logs
GROUP BY msno
LIMIT 100;


SELECT msno,
    SUM(CASE
        WHEN `date` BETWEEN '2017-03-01' AND '2017-03-15'
        THEN total_secs ELSE 0
    END) / 3600 AS previous_hours,
    SUM(CASE
        WHEN `date` BETWEEN '2017-03-16' AND '2017-03-30'
        THEN total_secs ELSE 0
    END) / 3600 AS recent_hours,
    ROUND(
        100.0 * (
            SUM(CASE WHEN `date` <= '2017-03-15'
                THEN total_secs ELSE 0 END)
            -
            SUM(CASE WHEN `date` >= '2017-03-16'
                THEN total_secs ELSE 0 END)
        ) / NULLIF(
            SUM(CASE WHEN `date` <= '2017-03-15'
                THEN total_secs ELSE 0 END), 0
        ), 2
    ) AS decline_percentage
FROM user_logs
WHERE `date` BETWEEN '2017-03-01' AND '2017-03-30'
GROUP BY msno
LIMIT 100;


SELECT msno,
       SUM(CASE
           WHEN `date` BETWEEN '2017-03-01' AND '2017-03-15'
           THEN total_secs ELSE 0
       END) / 3600 AS previous_hours,
       SUM(CASE
           WHEN `date` BETWEEN '2017-03-16' AND '2017-03-30'
           THEN total_secs ELSE 0
       END) / 3600 AS recent_hours,
       ROUND(
           100.0 * (
               SUM(CASE WHEN `date` <= '2017-03-15'
                   THEN total_secs ELSE 0 END)
               -
               SUM(CASE WHEN `date` >= '2017-03-16'
                   THEN total_secs ELSE 0 END)
           ) / NULLIF(
               SUM(CASE WHEN `date` <= '2017-03-15'
                   THEN total_secs ELSE 0 END), 0
           ), 2
       ) AS decline_percentage
FROM user_logs
WHERE `date` BETWEEN '2017-03-01' AND '2017-03-30'
GROUP BY msno
HAVING decline_percentage > 50
LIMIT 100;


WITH activity AS (
    SELECT msno,
        SUM(CASE
            WHEN `date` BETWEEN '2017-03-01' AND '2017-03-15'
            THEN total_secs ELSE 0
        END) AS previous_secs,
        SUM(CASE
            WHEN `date` BETWEEN '2017-03-16' AND '2017-03-30'
            THEN total_secs ELSE 0
        END) AS recent_secs
    FROM user_logs
    WHERE `date` BETWEEN '2017-03-01' AND '2017-03-30'
    GROUP BY msno
),
categories AS (
    SELECT t.msno, t.is_churn,
        CASE
            WHEN a.previous_secs IS NULL
                 OR a.previous_secs = 0 THEN 'Unknown'
            WHEN a.recent_secs < a.previous_secs * 0.5
                 THEN 'High Decline'
            WHEN a.recent_secs < a.previous_secs
                 THEN 'Low Decline'
            ELSE 'Stable or Increasing'
        END AS activity_status
    FROM train t
    LEFT JOIN activity a ON t.msno = a.msno
)
SELECT activity_status,
       COUNT(*) AS total_customers,
       SUM(is_churn) AS churn_customers,
       ROUND(AVG(is_churn) * 100, 2) AS churn_rate
FROM categories
GROUP BY activity_status;



SELECT COUNT(*) AS total_customers,
       COUNT(DISTINCT msno) AS unique_customers,
       SUM(is_churn) AS churn_customers
FROM train;

SELECT COUNT(*) AS total_customers,
       COUNT(l.msno) AS customers_with_logs,
       SUM(l.msno IS NULL) AS customers_without_logs
FROM train t
LEFT JOIN (
    SELECT DISTINCT msno
    FROM user_logs
    WHERE `date` BETWEEN '2017-03-01' AND '2017-03-30'
) l ON t.msno = l.msno;
