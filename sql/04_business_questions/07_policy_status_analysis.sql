SELECT
    policy_status,
    COUNT(*) AS policy_count,
    SUM(premium_amount) AS total_premium
FROM policies
GROUP BY policy_status
ORDER BY policy_count DESC;