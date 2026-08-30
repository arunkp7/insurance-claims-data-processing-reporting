SELECT
    payment_status,
    COUNT(*) AS payment_count,
    SUM(payment_amount) AS total_payment_amount,
    AVG(payment_amount) AS average_payment_amount
FROM payments
GROUP BY payment_status
ORDER BY total_payment_amount DESC;