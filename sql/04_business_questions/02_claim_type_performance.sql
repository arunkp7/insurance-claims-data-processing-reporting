SELECT
    claim_type,
    COUNT(*) AS claim_count,
    SUM(claim_amount) AS total_claim_amount,
    AVG(claim_amount) AS average_claim_amount
FROM claims
GROUP BY claim_type
ORDER BY total_claim_amount DESC;