from pathlib import Path
import pandas as pd


# ============================================================
# Paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = PROJECT_ROOT / "data" / "raw"


# ============================================================
# Load data
# ============================================================

customers = pd.read_csv(RAW_DIR / "customers.csv")
policies = pd.read_csv(RAW_DIR / "policies.csv")
claims = pd.read_csv(RAW_DIR / "claims.csv")
payments = pd.read_csv(RAW_DIR / "payments.csv")


datasets = {
    "Customers": customers,
    "Policies": policies,
    "Claims": claims,
    "Payments": payments,
}


# ============================================================
# Basic profiling
# ============================================================

print("=" * 70)
print("RAW DATA PROFILING REPORT")
print("=" * 70)


for name, df in datasets.items():

    print(f"\n{name}")
    print("-" * 70)

    print(f"Rows    : {len(df):,}")
    print(f"Columns : {len(df.columns)}")

    print("\nColumns:")
    for column in df.columns:
        print(f"  - {column}")


# ============================================================
# Missing values
# ============================================================

print("\n\n")
print("=" * 70)
print("MISSING VALUE ANALYSIS")
print("=" * 70)


for name, df in datasets.items():

    print(f"\n{name}")
    print("-" * 70)

    missing = df.isna().sum()

    missing = missing[missing > 0]

    if missing.empty:
        print("No missing values found.")
    else:
        print(missing.to_string())


# ============================================================
# Duplicate analysis
# ============================================================

print("\n\n")
print("=" * 70)
print("DUPLICATE KEY ANALYSIS")
print("=" * 70)


key_columns = {
    "Customers": "customer_id",
    "Policies": "policy_id",
    "Claims": "claim_id",
    "Payments": "payment_id",
}


for name, key in key_columns.items():

    df = datasets[name]

    duplicate_rows = df[key].duplicated(
        keep=False
    ).sum()

    duplicate_keys = df.loc[
        df[key].duplicated(keep=False),
        key
    ].nunique()

    print(f"\n{name}")
    print(f"Key                  : {key}")
    print(f"Duplicate rows       : {duplicate_rows:,}")
    print(f"Duplicate key values: {duplicate_keys:,}")


# ============================================================
# Value distribution
# ============================================================

print("\n\n")
print("=" * 70)
print("KEY VALUE DISTRIBUTIONS")
print("=" * 70)


print("\nCustomer Gender")
print(customers["gender"].value_counts(dropna=False))


print("\nCustomer Region")
print(customers["region"].value_counts(dropna=False))


print("\nCustomer Segment")
print(
    customers["customer_segment"]
    .value_counts(dropna=False)
)


print("\nPolicy Type")
print(
    policies["policy_type"]
    .value_counts(dropna=False)
)


print("\nPolicy Status")
print(
    policies["policy_status"]
    .value_counts(dropna=False)
)


print("\nClaim Status")
print(
    claims["claim_status"]
    .value_counts(dropna=False)
)


print("\nPayment Status")
print(
    payments["payment_status"]
    .value_counts(dropna=False)
)


print("\nPayment Method")
print(
    payments["payment_method"]
    .value_counts(dropna=False)
)


# ============================================================
# Numeric profiling
# ============================================================

print("\n\n")
print("=" * 70)
print("NUMERIC FIELD PROFILING")
print("=" * 70)


print("\nPremium Amount")
print(policies["premium_amount"].describe())


print("\nClaim Amount")
print(claims["claim_amount"].describe())


print("\nPayment Amount")
print(payments["payment_amount"].describe())


# ============================================================
# Date profiling
# ============================================================

print("\n\n")
print("=" * 70)
print("DATE PROFILING")
print("=" * 70)


date_columns = {
    "Customers": ["date_of_birth", "registration_date"],
    "Policies": ["policy_start_date", "policy_end_date"],
    "Claims": ["claim_date", "settlement_date"],
    "Payments": ["payment_date"],
}


for name, columns in date_columns.items():

    print(f"\n{name}")
    print("-" * 70)

    df = datasets[name]

    for column in columns:

        series = pd.to_datetime(
            df[column],
            errors="coerce"
        )

        print(
            f"{column}: "
            f"{series.min()} → {series.max()}"
        )


print("\n")
print("=" * 70)
print("PROFILING COMPLETE")
print("=" * 70)