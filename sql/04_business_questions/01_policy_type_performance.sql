SELECT
    policy_type,
    COUNT(*) AS policy_count,
    SUM(premium_amount) AS total_premium
FROM policies
GROUP BY policy_type
ORDER BY total_premium DESC;