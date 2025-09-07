WITH Categories AS (
    SELECT 'Low Salary' AS category
    UNION ALL
    SELECT 'Average Salary'
    UNION ALL
    SELECT 'High Salary'
),
TMP as (
    SELECT
        account_id,
        CASE 
            WHEN income < 20000 THEN 'Low Salary'
            WHEN income >= 20000 and income <= 50000 THEN 'Average Salary'
            ELSE 'High Salary'
        END AS category
    FROM Accounts)

SELECT 
    T1.category,
    count(T2.category) as accounts_count
FROM Categories T1
LEFT JOIN TMP T2 ON T1.category = T2.category
GROUP BY T1.category