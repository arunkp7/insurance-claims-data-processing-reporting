SELECT
    c.region,
    COUNT(cl.claim_id) AS claim_count,
    SUM(cl.claim_amount) AS total_claim_amount,
    AVG(cl.claim_amount) AS average_claim_amount
FROM claims cl
JOIN customers c
    ON cl.customer_id = c.customer_id
GROUP BY c.region
ORDER BY total_claim_amount DESC;