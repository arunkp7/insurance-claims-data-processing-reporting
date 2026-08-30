SELECT
    p.policy_type,
    COUNT(c.claim_id) AS claim_count,
    SUM(c.claim_amount) AS total_claim_amount,
    AVG(c.claim_amount) AS average_claim_amount
FROM policies p
JOIN claims c
    ON p.policy_id = c.policy_id
GROUP BY p.policy_type
ORDER BY total_claim_amount DESC;