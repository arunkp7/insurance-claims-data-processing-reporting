SELECT
    c.region,
    COUNT(cl.claim_id) AS unsettled_claim_count,
    SUM(cl.claim_amount) AS unsettled_claim_amount
FROM claims cl
JOIN customers c
    ON cl.customer_id = c.customer_id
WHERE cl.claim_status <> 'Settled'
GROUP BY c.region
ORDER BY unsettled_claim_count DESC;