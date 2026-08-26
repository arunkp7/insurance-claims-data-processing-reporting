# Data Quality Rules

## Customer Rules

1. customer_id must not be null.
2. customer_id must be unique.
3. customer_name should not be null.
4. registration_date must be a valid date.
5. gender must belong to the approved value list: Male, Female, Other.
6. region must belong to the approved value list: North, South, East, West, Central.
7. registration_date should not be later than the analysis end date.

## Policy Rules

1. policy_id must not be null.
2. policy_id must be unique.
3. customer_id must exist in the Customers dataset.
4. policy_start_date must be a valid date.
5. policy_end_date must be greater than policy_start_date.
6. premium_amount must be greater than zero.
7. policy_status must belong to the approved value list: Active, Expired, Cancelled.
8. policy_start_date must not be later than policy_end_date.

## Claim Rules

1. claim_id must not be null.
2. claim_id must be unique.
3. policy_id must exist in the Policies dataset.
4. customer_id must match the customer associated with the policy.
5. claim_date must be a valid date.
6. claim_amount must be greater than zero.
7. claim_status must belong to the approved value list: Submitted, Under Review, Approved, Rejected, Settled.
8. settlement_date must be greater than or equal to claim_date when populated.
9. settlement_date should be populated for Settled claims.
10. settlement_date should be null for claims that have not been settled.
11. claim_date should fall within the analysis period.
12. claim_date should not be later than the analysis end date.

## Payment Rules

1. payment_id must not be null.
2. payment_id must be unique.
3. claim_id must exist in the Claims dataset.
4. payment_amount must be greater than or equal to zero.
5. payment_date must be a valid date.
6. payment_date should not be earlier than the associated claim_date.
7. payment_status must belong to the approved value list: Pending, Completed, Failed, Cancelled.
8. payment_method must belong to the approved value list: Bank Transfer, Cheque, Online Transfer.
9. payment_date should not be later than the analysis end date.

## Referential Integrity Rules

1. Every policy must reference an existing customer.
2. Every claim must reference an existing policy.
3. Every payment must reference an existing claim.
4. A claim's customer_id must match the customer_id associated with its policy.

## Duplicate Rules

1. customer_id must be unique within Customers.
2. policy_id must be unique within Policies.
3. claim_id must be unique within Claims.
4. payment_id must be unique within Payments.