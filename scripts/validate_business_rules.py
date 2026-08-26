from pathlib import Path
import pandas as pd


# ============================================================
# Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"


# ============================================================
# Load datasets
# ============================================================

customers = pd.read_csv(RAW_DIR / "customers.csv")
policies = pd.read_csv(RAW_DIR / "policies.csv")
claims = pd.read_csv(RAW_DIR / "claims.csv")
payments = pd.read_csv(RAW_DIR / "payments.csv")


# Convert dates
customer_dates = ["registration_date", "date_of_birth"]

for column in customer_dates:
    customers[column] = pd.to_datetime(
        customers[column],
        errors="coerce",
    )

policy_dates = [
    "policy_start_date",
    "policy_end_date",
]

for column in policy_dates:
    policies[column] = pd.to_datetime(
        policies[column],
        errors="coerce",
    )

claim_dates = [
    "claim_date",
    "settlement_date",
]

for column in claim_dates:
    claims[column] = pd.to_datetime(
        claims[column],
        errors="coerce",
    )

payments["payment_date"] = pd.to_datetime(
    payments["payment_date"],
    errors="coerce",
)


# ============================================================
# Approved values
# ============================================================

APPROVED_GENDERS = {
    "Male",
    "Female",
    "Other",
}

APPROVED_REGIONS = {
    "North",
    "South",
    "East",
    "West",
    "Central",
}

APPROVED_POLICY_STATUSES = {
    "Active",
    "Expired",
    "Cancelled",
}

APPROVED_CLAIM_STATUSES = {
    "Submitted",
    "Under Review",
    "Approved",
    "Rejected",
    "Settled",
}

APPROVED_PAYMENT_STATUSES = {
    "Pending",
    "Completed",
    "Failed",
    "Cancelled",
}


# ============================================================
# Helper
# ============================================================

results = []


def add_result(dataset, rule, failed_rows):
    results.append(
        {
            "dataset": dataset,
            "rule": rule,
            "failed_rows": len(failed_rows),
        }
    )


# ============================================================
# CUSTOMER RULES
# ============================================================

# 1. customer_id must not be null
failed = customers[
    customers["customer_id"].isna()
]
add_result(
    "Customers",
    "customer_id must not be null",
    failed,
)


# 2. customer_id must be unique
failed = customers[
    customers["customer_id"].duplicated(
        keep=False
    )
]
add_result(
    "Customers",
    "customer_id must be unique",
    failed,
)


# 3. customer_name should not be null
failed = customers[
    customers["customer_name"].isna()
]
add_result(
    "Customers",
    "customer_name should not be null",
    failed,
)


# 4. registration_date must be valid
failed = customers[
    customers["registration_date"].isna()
]
add_result(
    "Customers",
    "registration_date must be a valid date",
    failed,
)


# 5. gender approved list
failed = customers[
    ~customers["gender"].isin(APPROVED_GENDERS)
    | customers["gender"].isna()
]
add_result(
    "Customers",
    "gender must belong to approved values",
    failed,
)


# 6. region approved list
failed = customers[
    ~customers["region"].isin(APPROVED_REGIONS)
    | customers["region"].isna()
]
add_result(
    "Customers",
    "region must belong to approved values",
    failed,
)


# ============================================================
# POLICY RULES
# ============================================================

# 1. policy_id must not be null
failed = policies[
    policies["policy_id"].isna()
]
add_result(
    "Policies",
    "policy_id must not be null",
    failed,
)


# 2. policy_id must be unique
failed = policies[
    policies["policy_id"].duplicated(
        keep=False
    )
]
add_result(
    "Policies",
    "policy_id must be unique",
    failed,
)


# 3. customer_id must exist in Customers
customer_ids = set(
    customers["customer_id"].dropna()
)

failed = policies[
    policies["customer_id"].isna()
    |
    ~policies["customer_id"].isin(customer_ids)
]

add_result(
    "Policies",
    "customer_id must exist in Customers",
    failed,
)


# 4. policy_start_date valid
failed = policies[
    policies["policy_start_date"].isna()
]
add_result(
    "Policies",
    "policy_start_date must be valid",
    failed,
)


# 5. policy_end_date > policy_start_date
failed = policies[
    policies["policy_end_date"].isna()
    |
    policies["policy_start_date"].isna()
    |
    (
        policies["policy_end_date"]
        <=
        policies["policy_start_date"]
    )
]

add_result(
    "Policies",
    "policy_end_date must be greater than policy_start_date",
    failed,
)


# 6. premium > 0
failed = policies[
    policies["premium_amount"].isna()
    |
    (policies["premium_amount"] <= 0)
]

add_result(
    "Policies",
    "premium_amount must be greater than zero",
    failed,
)


# 7. policy status approved
failed = policies[
    ~policies["policy_status"].isin(
        APPROVED_POLICY_STATUSES
    )
    |
    policies["policy_status"].isna()
]

add_result(
    "Policies",
    "policy_status must belong to approved values",
    failed,
)


# ============================================================
# CLAIM RULES
# ============================================================

# 1. claim_id not null
failed = claims[
    claims["claim_id"].isna()
]
add_result(
    "Claims",
    "claim_id must not be null",
    failed,
)


# 2. claim_id unique
failed = claims[
    claims["claim_id"].duplicated(
        keep=False
    )
]
add_result(
    "Claims",
    "claim_id must be unique",
    failed,
)


# 3. policy_id exists in Policies
policy_ids = set(
    policies["policy_id"].dropna()
)

failed = claims[
    claims["policy_id"].isna()
    |
    ~claims["policy_id"].isin(policy_ids)
]

add_result(
    "Claims",
    "policy_id must exist in Policies",
    failed,
)


# 4. customer_id matches policy customer
policy_lookup = (
    policies[
        ["policy_id", "customer_id"]
    ]
    .dropna(subset=["policy_id"])
    .drop_duplicates("policy_id")
    .set_index("policy_id")["customer_id"]
)

claims["expected_customer_id"] = (
    claims["policy_id"].map(policy_lookup)
)

failed = claims[
    claims["customer_id"].notna()
    &
    claims["expected_customer_id"].notna()
    &
    (
        claims["customer_id"]
        !=
        claims["expected_customer_id"]
    )
]

add_result(
    "Claims",
    "customer_id must match policy customer",
    failed,
)


# 5. claim_date valid
failed = claims[
    claims["claim_date"].isna()
]
add_result(
    "Claims",
    "claim_date must be valid",
    failed,
)


# 6. claim_amount > 0
failed = claims[
    claims["claim_amount"].isna()
    |
    (claims["claim_amount"] <= 0)
]

add_result(
    "Claims",
    "claim_amount must be greater than zero",
    failed,
)


# 7. claim_status approved
failed = claims[
    ~claims["claim_status"].isin(
        APPROVED_CLAIM_STATUSES
    )
    |
    claims["claim_status"].isna()
]

add_result(
    "Claims",
    "claim_status must belong to approved values",
    failed,
)


# 8. settlement_date >= claim_date
failed = claims[
    claims["settlement_date"].notna()
    &
    claims["claim_date"].notna()
    &
    (
        claims["settlement_date"]
        <
        claims["claim_date"]
    )
]

add_result(
    "Claims",
    "settlement_date must be >= claim_date",
    failed,
)


# 9. Settled claims need settlement date
failed = claims[
    (claims["claim_status"] == "Settled")
    &
    claims["settlement_date"].isna()
]

add_result(
    "Claims",
    "Settled claims must have settlement_date",
    failed,
)


# ============================================================
# PAYMENT RULES
# ============================================================

# 1. payment_id not null
failed = payments[
    payments["payment_id"].isna()
]
add_result(
    "Payments",
    "payment_id must not be null",
    failed,
)


# 2. payment_id unique
failed = payments[
    payments["payment_id"].duplicated(
        keep=False
    )
]
add_result(
    "Payments",
    "payment_id must be unique",
    failed,
)


# 3. claim_id exists in Claims
claim_ids = set(
    claims["claim_id"].dropna()
)

failed = payments[
    payments["claim_id"].isna()
    |
    ~payments["claim_id"].isin(claim_ids)
]

add_result(
    "Payments",
    "claim_id must exist in Claims",
    failed,
)


# 4. payment_amount >= 0
failed = payments[
    payments["payment_amount"].isna()
    |
    (payments["payment_amount"] < 0)
]

add_result(
    "Payments",
    "payment_amount must be >= 0",
    failed,
)


# 5. payment_date valid
failed = payments[
    payments["payment_date"].isna()
]

add_result(
    "Payments",
    "payment_date must be valid",
    failed,
)


# 6. payment_date >= claim_date
claim_date_lookup = (
    claims[
        ["claim_id", "claim_date"]
    ]
    .dropna(subset=["claim_id"])
    .drop_duplicates("claim_id")
    .set_index("claim_id")["claim_date"]
)

payments["claim_date"] = (
    payments["claim_id"].map(
        claim_date_lookup
    )
)

failed = payments[
    payments["payment_date"].notna()
    &
    payments["claim_date"].notna()
    &
    (
        payments["payment_date"]
        <
        payments["claim_date"]
    )
]

add_result(
    "Payments",
    "payment_date must not be earlier than claim_date",
    failed,
)


# 7. payment status approved
failed = payments[
    ~payments["payment_status"].isin(
        APPROVED_PAYMENT_STATUSES
    )
    |
    payments["payment_status"].isna()
]

add_result(
    "Payments",
    "payment_status must belong to approved values",
    failed,
)


# ============================================================
# Output
# ============================================================

results_df = pd.DataFrame(results)


print("=" * 80)
print("BUSINESS RULE VALIDATION REPORT")
print("=" * 80)

print(
    results_df.to_string(index=False)
)


print("\n")
print("=" * 80)
print("SUMMARY")
print("=" * 80)

total_failed = results_df["failed_rows"].sum()

print(
    f"Total failed rule checks: "
    f"{total_failed:,}"
)

print(
    f"Rules with failures: "
    f"{(results_df['failed_rows'] > 0).sum()}"
)

print(
    f"Rules passing: "
    f"{(results_df['failed_rows'] == 0).sum()}"
)

print("=" * 80)