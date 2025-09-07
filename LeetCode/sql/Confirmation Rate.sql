SELECT
    T1.user_id,
    ROUND(
        IFNULL(
            COUNT(CASE WHEN T2.action = 'confirmed' THEN T2.user_id END) 
            / 
            COUNT(T2.user_id),
            0),
        2) as confirmation_rate
FROM Signups T1
LEFT JOIN Confirmations T2 
ON T1.user_id = T2.user_id
GROUP BY T1.user_id