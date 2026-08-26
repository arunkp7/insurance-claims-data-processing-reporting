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


print("=" * 70)
print("REFERENTIAL INTEGRITY VALIDATION")
print("=" * 70)


# ============================================================
# 1. Policies → Customers
# ============================================================

customer_ids = set(
    customers["customer_id"]
    .dropna()
)

policy_customer_ids = set(
    policies["customer_id"]
    .dropna()
)

invalid_policy_customers = policy_customer_ids - customer_ids

print("\n1. Policies → Customers")
print("-" * 70)

print(
    f"Invalid customer references: "
    f"{len(invalid_policy_customers):,}"
)

if invalid_policy_customers:
    print("Sample invalid IDs:")
    print(
        list(invalid_policy_customers)[:10]
    )


# ============================================================
# 2. Claims → Policies
# ============================================================

policy_ids = set(
    policies["policy_id"]
    .dropna()
)

claim_policy_ids = set(
    claims["policy_id"]
    .dropna()
)

invalid_claim_policies = (
    claim_policy_ids - policy_ids
)

print("\n2. Claims → Policies")
print("-" * 70)

print(
    f"Invalid policy references: "
    f"{len(invalid_claim_policies):,}"
)

if invalid_claim_policies:
    print("Sample invalid IDs:")
    print(
        list(invalid_claim_policies)[:10]
    )


# ============================================================
# 3. Payments → Claims
# ============================================================

claim_ids = set(
    claims["claim_id"]
    .dropna()
)

payment_claim_ids = set(
    payments["claim_id"]
    .dropna()
)

invalid_payment_claims = (
    payment_claim_ids - claim_ids
)

print("\n3. Payments → Claims")
print("-" * 70)

print(
    f"Invalid claim references: "
    f"{len(invalid_payment_claims):,}"
)

if invalid_payment_claims:
    print("Sample invalid IDs:")
    print(
        list(invalid_payment_claims)[:10]
    )


# ============================================================
# 4. Claims.customer_id → Policies.customer_id
# ============================================================

policy_customer_lookup = (
    policies[
        ["policy_id", "customer_id"]
    ]
    .dropna(subset=["policy_id"])
    .drop_duplicates("policy_id")
    .set_index("policy_id")["customer_id"]
)

claims_with_policy_customer = claims.copy()

claims_with_policy_customer[
    "expected_customer_id"
] = claims_with_policy_customer[
    "policy_id"
].map(policy_customer_lookup)

customer_mismatches = (
    claims_with_policy_customer[
        claims_with_policy_customer["customer_id"].notna()
        &
        claims_with_policy_customer["expected_customer_id"].notna()
        &
        (
            claims_with_policy_customer["customer_id"]
            !=
            claims_with_policy_customer["expected_customer_id"]
        )
    ]
)

print("\n4. Claims Customer → Policy Customer")
print("-" * 70)

print(
    f"Customer-policy mismatches: "
    f"{len(customer_mismatches):,}"
)

if not customer_mismatches.empty:

    print("\nSample mismatches:")

    print(
        customer_mismatches[
            [
                "claim_id",
                "policy_id",
                "customer_id",
                "expected_customer_id",
            ]
        ]
        .head(10)
        .to_string(index=False)
    )


# ============================================================
# 5. Summary
# ============================================================

print("\n")
print("=" * 70)
print("VALIDATION SUMMARY")
print("=" * 70)

print(
    f"""
Policies with invalid customer references : {len(invalid_policy_customers):,}
Claims with invalid policy references     : {len(invalid_claim_policies):,}
Payments with invalid claim references    : {len(invalid_payment_claims):,}
Customer-policy mismatches in claims      : {len(customer_mismatches):,}
"""
)

print("=" * 70)
print("RELATIONSHIP VALIDATION COMPLETE")
print("=" * 70)