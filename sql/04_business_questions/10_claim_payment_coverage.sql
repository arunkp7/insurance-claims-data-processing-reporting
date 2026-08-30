SELECT
    SUM(p.payment_amount) * 100.0
    / SUM(c.claim_amount) AS claim_payment_coverage
FROM payments p
JOIN claims c
    ON p.claim_id = c.claim_id;