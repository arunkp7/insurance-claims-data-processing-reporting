SELECT
    claim_status,
    COUNT(*) AS claim_count,
    SUM(claim_amount) AS total_claim_amount,
    AVG(claim_amount) AS average_claim_amount
FROM claims
GROUP BY claim_status
ORDER BY claim_count DESC;