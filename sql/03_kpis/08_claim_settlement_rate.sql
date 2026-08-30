SELECT
    COUNT(CASE WHEN claim_status = 'Settled' THEN 1 END) * 100.0
    / COUNT(*) AS claim_settlement_rate
FROM claims;