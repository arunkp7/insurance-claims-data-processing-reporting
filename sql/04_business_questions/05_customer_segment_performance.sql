SELECT
    c.customer_segment,
    COUNT(DISTINCT c.customer_id) AS customer_count,
    COUNT(p.policy_id) AS policy_count,
    SUM(p.premium_amount) AS total_premium
FROM customers c
JOIN policies p
    ON c.customer_id = p.customer_id
GROUP BY c.customer_segment
ORDER BY total_premium DESC;