from pathlib import Path
from datetime import datetime, timedelta
import random

import pandas as pd
from faker import Faker


# ============================================================
# Configuration
# ============================================================

SEED = 42

CUSTOMER_COUNT = 2_000
POLICY_COUNT = 3_000
CLAIM_COUNT = 5_000

ANALYSIS_START = datetime(2023, 1, 1)
ANALYSIS_END = datetime(2025, 12, 31)

random.seed(SEED)
Faker.seed(SEED)

fake = Faker("en_IN")


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

RAW_DIR = PROJECT_ROOT / "data" / "raw"
QC_DIR = PROJECT_ROOT / "data" / "quality_control"

RAW_DIR.mkdir(parents=True, exist_ok=True)
QC_DIR.mkdir(parents=True, exist_ok=True)


# ============================================================
# Reference data
# ============================================================

CITY_REGION = {
    "Delhi": "North",
    "Gurgaon": "North",
    "Jaipur": "North",
    "Chandigarh": "North",
    "Mumbai": "West",
    "Pune": "West",
    "Ahmedabad": "West",
    "Bengaluru": "South",
    "Chennai": "South",
    "Hyderabad": "South",
    "Kochi": "South",
    "Kolkata": "East",
    "Bhubaneswar": "East",
    "Lucknow": "Central",
    "Bhopal": "Central",
}

CUSTOMER_SEGMENTS = [
    "Standard",
    "Premium",
    "Corporate",
]

GENDERS = [
    "Male",
    "Female",
    "Other",
]

POLICY_TYPES = [
    "Auto",
    "Health",
    "Home",
    "Travel",
    "Life",
]

POLICY_STATUSES = [
    "Active",
    "Expired",
    "Cancelled",
]

CLAIM_STATUSES = [
    "Submitted",
    "Under Review",
    "Approved",
    "Rejected",
    "Settled",
]

PAYMENT_STATUSES = [
    "Pending",
    "Completed",
    "Failed",
    "Cancelled",
]

PAYMENT_METHODS = [
    "Bank Transfer",
    "Cheque",
    "Online Transfer",
]


CLAIM_TYPES = {
    "Auto": [
        "Accident",
        "Theft",
        "Vehicle Damage",
    ],
    "Health": [
        "Hospitalization",
        "Medical Treatment",
        "Emergency",
    ],
    "Home": [
        "Property Damage",
        "Fire",
        "Theft",
    ],
    "Travel": [
        "Trip Cancellation",
        "Medical Emergency",
        "Lost Baggage",
    ],
    "Life": [
        "Death Benefit",
        "Critical Illness",
    ],
}


# ============================================================
# Helper functions
# ============================================================

def random_date(start_date, end_date):
    """Return a random datetime between two dates."""
    delta = end_date - start_date
    random_days = random.randint(0, delta.days)
    return start_date + timedelta(days=random_days)


def random_date_of_birth():
    """Generate a DOB corresponding approximately to age 18-75."""
    end_date = datetime(2007, 12, 31)
    start_date = datetime(1950, 1, 1)
    return random_date(start_date, end_date)


def generate_premium(policy_type):
    """Generate a synthetic annual premium based on policy type."""

    ranges = {
        "Auto": (15_000, 60_000),
        "Health": (20_000, 100_000),
        "Home": (15_000, 75_000),
        "Travel": (2_000, 20_000),
        "Life": (25_000, 150_000),
    }

    low, high = ranges[policy_type]

    return round(random.uniform(low, high), 2)


def generate_claim_amount(policy_type):
    """Generate a synthetic claim amount based on policy type."""

    ranges = {
        "Auto": (10_000, 500_000),
        "Health": (10_000, 600_000),
        "Home": (15_000, 700_000),
        "Travel": (5_000, 150_000),
        "Life": (100_000, 1_500_000),
    }

    low, high = ranges[policy_type]

    # Squared random value produces more moderate claims
    # and fewer very high-value claims.
    value = low + (random.random() ** 2) * (high - low)

    return round(value, 2)


# ============================================================
# Customers
# ============================================================

def generate_customers():
    customers = []

    for i in range(1, CUSTOMER_COUNT + 1):

        city = random.choice(list(CITY_REGION.keys()))

        customer = {
            "customer_id": f"CUST{i:05d}",
            "customer_name": fake.name(),
            "gender": random.choices(
                GENDERS,
                weights=[48, 48, 4],
                k=1,
            )[0],
            "date_of_birth": random_date_of_birth().date(),
            "city": city,
            "region": CITY_REGION[city],
            "customer_segment": random.choices(
                CUSTOMER_SEGMENTS,
                weights=[65, 25, 10],
                k=1,
            )[0],
            "registration_date": random_date(
                datetime(2018, 1, 1),
                ANALYSIS_END,
            ).date(),
        }

        customers.append(customer)

    return pd.DataFrame(customers)


# ============================================================
# Policies
# ============================================================

def generate_policies(customers):
    customer_ids = customers["customer_id"].tolist()

    policies = []

    for i in range(1, POLICY_COUNT + 1):

        customer_id = random.choice(customer_ids)
        policy_type = random.choices(
            POLICY_TYPES,
            weights=[35, 30, 15, 10, 10],
            k=1,
        )[0]

        start_date = random_date(
            datetime(2022, 1, 1),
            datetime(2025, 6, 30),
        )

        end_date = start_date + timedelta(days=365)

        if end_date >= ANALYSIS_END:
            status = "Active"
        else:
            status = random.choices(
                ["Expired", "Cancelled"],
                weights=[90, 10],
                k=1,
            )[0]

        policy = {
            "policy_id": f"POL{i:05d}",
            "customer_id": customer_id,
            "policy_type": policy_type,
            "policy_start_date": start_date.date(),
            "policy_end_date": end_date.date(),
            "premium_amount": generate_premium(policy_type),
            "policy_status": status,
        }

        policies.append(policy)

    return pd.DataFrame(policies)


# ============================================================
# Claims
# ============================================================

def generate_claims(policies):
    claims = []

    for i in range(1, CLAIM_COUNT + 1):

        policy = policies.sample(n=1).iloc[0]

        policy_type = policy["policy_type"]
        policy_id = policy["policy_id"]
        customer_id = policy["customer_id"]

        claim_date = random_date(
            ANALYSIS_START,
            ANALYSIS_END,
        )

        claim_type = random.choice(
            CLAIM_TYPES[policy_type]
        )

        claim_amount = generate_claim_amount(policy_type)

        claim_status = random.choices(
            CLAIM_STATUSES,
            weights=[10, 12, 15, 8, 55],
            k=1,
        )[0]

        settlement_date = None

        if claim_status == "Settled":
            settlement_days = random.randint(5, 90)

            settlement_date = claim_date + timedelta(
                days=settlement_days
            )

            # Keep settlement within the analysis period.
            if settlement_date > ANALYSIS_END:
                settlement_date = ANALYSIS_END

        description = f"{claim_type} claim for {policy_type.lower()} insurance"

        claim = {
            "claim_id": f"CLM{i:05d}",
            "policy_id": policy_id,
            "customer_id": customer_id,
            "claim_date": claim_date.date(),
            "claim_type": claim_type,
            "claim_amount": claim_amount,
            "claim_status": claim_status,
            "settlement_date": (
                settlement_date.date()
                if settlement_date
                else None
            ),
            "description": description,
        }

        claims.append(claim)

    return pd.DataFrame(claims)


# ============================================================
# Payments
# ============================================================

def generate_payments(claims):
    payments = []

    payment_counter = 1

    for _, claim in claims.iterrows():

        claim_status = claim["claim_status"]

        # Only some approved/settled claims receive payments.
        if claim_status not in ["Approved", "Settled"]:
            continue

        number_of_payments = random.choices(
            [1, 2, 3],
            weights=[75, 20, 5],
            k=1,
        )[0]

        claim_amount = float(claim["claim_amount"])

        # Generate a payout percentage.
        payout_percentage = random.uniform(0.60, 1.00)

        total_payment = round(
            claim_amount * payout_percentage,
            2,
        )

        # Split payment across multiple transactions.
        remaining_amount = total_payment

        for payment_number in range(number_of_payments):

            if payment_number == number_of_payments - 1:
                payment_amount = remaining_amount
            else:
                # Leave enough for remaining payments.
                minimum_remaining = (
                    number_of_payments - payment_number - 1
                )

                max_payment = remaining_amount - minimum_remaining

                if max_payment <= 0:
                    payment_amount = remaining_amount
                else:
                    payment_amount = random.uniform(
                        0,
                        max_payment,
                    )

            payment_amount = round(
                max(payment_amount, 0),
                2,
            )

            remaining_amount = round(
                remaining_amount - payment_amount,
                2,
            )

            claim_date = pd.to_datetime(
                claim["claim_date"]
            ).to_pydatetime()

            payment_date = random_date(
                claim_date,
                ANALYSIS_END,
            )

            payment = {
                "payment_id": f"PAY{payment_counter:05d}",
                "claim_id": claim["claim_id"],
                "payment_date": payment_date.date(),
                "payment_amount": payment_amount,
                "payment_status": random.choices(
                    PAYMENT_STATUSES,
                    weights=[5, 88, 4, 3],
                    k=1,
                )[0],
                "payment_method": random.choice(
                    PAYMENT_METHODS
                ),
            }

            payments.append(payment)

            payment_counter += 1

    return pd.DataFrame(payments)


# ============================================================
# Data-quality issue injection
# ============================================================

def inject_quality_issues(customers, policies, claims, payments):
    """
    Introduce controlled data-quality problems into the raw data.

    Returns:
        modified datasets and an issue log.
    """

    issues = []

    def log_issue(dataset, record_id, issue_type, original, corrupted):
        issues.append(
            {
                "dataset": dataset,
                "record_id": record_id,
                "issue_type": issue_type,
                "original_value": original,
                "corrupted_value": corrupted,
            }
        )

    # --------------------------------------------------------
    # Customer issues
    # --------------------------------------------------------

    # Missing customer names
    customer_indices = random.sample(
        list(customers.index),
        10,
    )

    for idx in customer_indices:
        original = customers.at[idx, "customer_name"]

        customers.at[idx, "customer_name"] = None

        log_issue(
            "Customers",
            customers.at[idx, "customer_id"],
            "Missing customer name",
            original,
            None,
        )

    # Missing regions
    customer_indices = random.sample(
        list(customers.index),
        10,
    )

    for idx in customer_indices:
        original = customers.at[idx, "region"]

        customers.at[idx, "region"] = None

        log_issue(
            "Customers",
            customers.at[idx, "customer_id"],
            "Missing region",
            original,
            None,
        )

    # Invalid genders
    customer_indices = random.sample(
        list(customers.index),
        5,
    )

    for idx in customer_indices:
        original = customers.at[idx, "gender"]

        customers.at[idx, "gender"] = "Unknown"

        log_issue(
            "Customers",
            customers.at[idx, "customer_id"],
            "Invalid gender",
            original,
            "Unknown",
        )

    # Missing registration dates
    customer_indices = random.sample(
        list(customers.index),
        5,
    )

    for idx in customer_indices:
        original = customers.at[idx, "registration_date"]

        customers.at[idx, "registration_date"] = None

        log_issue(
            "Customers",
            customers.at[idx, "customer_id"],
            "Missing registration date",
            original,
            None,
        )

    # Duplicate customer IDs
    duplicate_indices = random.sample(
        list(customers.index),
        10,
    )

    for idx in duplicate_indices:
        source_idx = random.choice(
            [i for i in customers.index if i != idx]
        )

        original = customers.at[idx, "customer_id"]
        corrupted = customers.at[source_idx, "customer_id"]

        customers.at[idx, "customer_id"] = corrupted

        log_issue(
            "Customers",
            original,
            "Duplicate customer ID",
            original,
            corrupted,
        )

    # --------------------------------------------------------
    # Policy issues
    # --------------------------------------------------------

    # Missing customer IDs
    policy_indices = random.sample(
        list(policies.index),
        8,
    )

    for idx in policy_indices:
        original = policies.at[idx, "customer_id"]

        policies.at[idx, "customer_id"] = None

        log_issue(
            "Policies",
            policies.at[idx, "policy_id"],
            "Missing customer ID",
            original,
            None,
        )

    # Invalid customer references
    policy_indices = random.sample(
        list(policies.index),
        10,
    )

    for idx in policy_indices:
        original = policies.at[idx, "customer_id"]

        policies.at[idx, "customer_id"] = "CUST99999"

        log_issue(
            "Policies",
            policies.at[idx, "policy_id"],
            "Invalid customer reference",
            original,
            "CUST99999",
        )

    # Negative premiums
    policy_indices = random.sample(
        list(policies.index),
        5,
    )

    for idx in policy_indices:
        original = policies.at[idx, "premium_amount"]

        policies.at[idx, "premium_amount"] = -abs(original)

        log_issue(
            "Policies",
            policies.at[idx, "policy_id"],
            "Negative premium",
            original,
            policies.at[idx, "premium_amount"],
        )

    # Invalid policy statuses
    policy_indices = random.sample(
        list(policies.index),
        5,
    )

    for idx in policy_indices:
        original = policies.at[idx, "policy_status"]

        policies.at[idx, "policy_status"] = "Unknown"

        log_issue(
            "Policies",
            policies.at[idx, "policy_id"],
            "Invalid policy status",
            original,
            "Unknown",
        )

    # Invalid policy date relationship
    policy_indices = random.sample(
        list(policies.index),
        5,
    )

    for idx in policy_indices:
        original = policies.at[idx, "policy_end_date"]

        start_date = policies.at[idx, "policy_start_date"]

        invalid_end_date = (
            pd.to_datetime(start_date) - timedelta(days=30)
        ).date()

        policies.at[idx, "policy_end_date"] = invalid_end_date

        log_issue(
            "Policies",
            policies.at[idx, "policy_id"],
            "Policy end date before start date",
            original,
            invalid_end_date,
        )

    # Duplicate policy IDs
    duplicate_indices = random.sample(
        list(policies.index),
        10,
    )

    for idx in duplicate_indices:
        source_idx = random.choice(
            [i for i in policies.index if i != idx]
        )

        original = policies.at[idx, "policy_id"]
        corrupted = policies.at[source_idx, "policy_id"]

        policies.at[idx, "policy_id"] = corrupted

        log_issue(
            "Policies",
            original,
            "Duplicate policy ID",
            original,
            corrupted,
        )

    # --------------------------------------------------------
    # Claim issues
    # --------------------------------------------------------

    # Missing policy IDs
    claim_indices = random.sample(
        list(claims.index),
        8,
    )

    for idx in claim_indices:
        original = claims.at[idx, "policy_id"]

        claims.at[idx, "policy_id"] = None

        log_issue(
            "Claims",
            claims.at[idx, "claim_id"],
            "Missing policy ID",
            original,
            None,
        )

    # Invalid policy references
    claim_indices = random.sample(
        list(claims.index),
        10,
    )

    for idx in claim_indices:
        original = claims.at[idx, "policy_id"]

        claims.at[idx, "policy_id"] = "POL99999"

        log_issue(
            "Claims",
            claims.at[idx, "claim_id"],
            "Invalid policy reference",
            original,
            "POL99999",
        )

    # Customer/policy mismatch
    claim_indices = random.sample(
        list(claims.index),
        6,
    )

    for idx in claim_indices:
        original = claims.at[idx, "customer_id"]

        claims.at[idx, "customer_id"] = "CUST99998"

        log_issue(
            "Claims",
            claims.at[idx, "claim_id"],
            "Customer-policy mismatch",
            original,
            "CUST99998",
        )

    # Negative claim amounts
    claim_indices = random.sample(
        list(claims.index),
        10,
    )

    for idx in claim_indices:
        original = claims.at[idx, "claim_amount"]

        claims.at[idx, "claim_amount"] = -abs(original)

        log_issue(
            "Claims",
            claims.at[idx, "claim_id"],
            "Negative claim amount",
            original,
            claims.at[idx, "claim_amount"],
        )

    # Invalid claim statuses
    claim_indices = random.sample(
        list(claims.index),
        8,
    )

    for idx in claim_indices:
        original = claims.at[idx, "claim_status"]

        claims.at[idx, "claim_status"] = "Unknown"

        log_issue(
            "Claims",
            claims.at[idx, "claim_id"],
            "Invalid claim status",
            original,
            "Unknown",
        )

    # Settlement date before claim date
    claim_indices = random.sample(
        list(claims.index),
        5,
    )

    for idx in claim_indices:
        original = claims.at[idx, "settlement_date"]

        claim_date = pd.to_datetime(
            claims.at[idx, "claim_date"]
        )

        invalid_settlement = (
            claim_date - timedelta(days=10)
        ).date()

        claims.at[idx, "settlement_date"] = invalid_settlement

        log_issue(
            "Claims",
            claims.at[idx, "claim_id"],
            "Settlement date before claim date",
            original,
            invalid_settlement,
        )

    # Settled claim without settlement date
    settled_claims = claims[
        claims["claim_status"] == "Settled"
    ]

    if len(settled_claims) >= 5:

        claim_indices = random.sample(
            list(settled_claims.index),
            5,
        )

        for idx in claim_indices:
            original = claims.at[idx, "settlement_date"]

            claims.at[idx, "settlement_date"] = None

            log_issue(
                "Claims",
                claims.at[idx, "claim_id"],
                "Settled claim missing settlement date",
                original,
                None,
            )

    # Non-settled claim with settlement date
    non_settled = claims[
        claims["claim_status"] != "Settled"
    ]

    claim_indices = random.sample(
        list(non_settled.index),
        5,
    )

    for idx in claim_indices:
        original = claims.at[idx, "settlement_date"]

        claim_date = pd.to_datetime(
            claims.at[idx, "claim_date"]
        )

        fake_settlement = (
            claim_date + timedelta(days=30)
        ).date()

        claims.at[idx, "settlement_date"] = fake_settlement

        log_issue(
            "Claims",
            claims.at[idx, "claim_id"],
            "Non-settled claim has settlement date",
            original,
            fake_settlement,
        )

    # Duplicate claim IDs
    duplicate_indices = random.sample(
        list(claims.index),
        15,
    )

    for idx in duplicate_indices:
        source_idx = random.choice(
            [i for i in claims.index if i != idx]
        )

        original = claims.at[idx, "claim_id"]
        corrupted = claims.at[source_idx, "claim_id"]

        claims.at[idx, "claim_id"] = corrupted

        log_issue(
            "Claims",
            original,
            "Duplicate claim ID",
            original,
            corrupted,
        )

    # --------------------------------------------------------
    # Payment issues
    # --------------------------------------------------------

    if not payments.empty:

        # Invalid claim references
        payment_indices = random.sample(
            list(payments.index),
            min(8, len(payments)),
        )

        for idx in payment_indices:
            original = payments.at[idx, "claim_id"]

            payments.at[idx, "claim_id"] = "CLM99999"

            log_issue(
                "Payments",
                payments.at[idx, "payment_id"],
                "Invalid claim reference",
                original,
                "CLM99999",
            )

        # Negative payment amounts
        payment_indices = random.sample(
            list(payments.index),
            min(5, len(payments)),
        )

        for idx in payment_indices:
            original = payments.at[idx, "payment_amount"]

            payments.at[idx, "payment_amount"] = -abs(original)

            log_issue(
                "Payments",
                payments.at[idx, "payment_id"],
                "Negative payment amount",
                original,
                payments.at[idx, "payment_amount"],
            )

        # Invalid payment status
        payment_indices = random.sample(
            list(payments.index),
            min(5, len(payments)),
        )

        for idx in payment_indices:
            original = payments.at[idx, "payment_status"]

            payments.at[idx, "payment_status"] = "Unknown"

            log_issue(
                "Payments",
                payments.at[idx, "payment_id"],
                "Invalid payment status",
                original,
                "Unknown",
            )

        # Duplicate payment IDs
        payment_indices = random.sample(
            list(payments.index),
            min(10, len(payments)),
        )

        for idx in payment_indices:
            source_idx = random.choice(
                [i for i in payments.index if i != idx]
            )

            original = payments.at[idx, "payment_id"]
            corrupted = payments.at[source_idx, "payment_id"]

            payments.at[idx, "payment_id"] = corrupted

            log_issue(
                "Payments",
                original,
                "Duplicate payment ID",
                original,
                corrupted,
            )

    issue_log = pd.DataFrame(issues)

    return customers, policies, claims, payments, issue_log


# ============================================================
# Main
# ============================================================

def main():

    print("=" * 60)
    print("Insurance Claims - Raw Data Generator")
    print("=" * 60)

    print("\nGenerating customers...")
    customers = generate_customers()

    print("Generating policies...")
    policies = generate_policies(customers)

    print("Generating claims...")
    claims = generate_claims(policies)

    print("Generating payments...")
    payments = generate_payments(claims)

    print("\nInjecting controlled data-quality issues...")

    (
        customers,
        policies,
        claims,
        payments,
        issue_log,
    ) = inject_quality_issues(
        customers,
        policies,
        claims,
        payments,
    )

    # --------------------------------------------------------
    # Save files
    # --------------------------------------------------------

    customers.to_csv(
        RAW_DIR / "customers.csv",
        index=False,
    )

    policies.to_csv(
        RAW_DIR / "policies.csv",
        index=False,
    )

    claims.to_csv(
        RAW_DIR / "claims.csv",
        index=False,
    )

    payments.to_csv(
        RAW_DIR / "payments.csv",
        index=False,
    )

    issue_log.to_csv(
        QC_DIR / "data_quality_injection_log.csv",
        index=False,
    )

    # --------------------------------------------------------
    # Summary
    # --------------------------------------------------------

    print("\nGeneration complete.")
    print("-" * 60)

    print(f"Customers : {len(customers):,}")
    print(f"Policies  : {len(policies):,}")
    print(f"Claims    : {len(claims):,}")
    print(f"Payments  : {len(payments):,}")
    print(f"QC Issues : {len(issue_log):,}")

    print("\nFiles created:")
    print(f"  {RAW_DIR / 'customers.csv'}")
    print(f"  {RAW_DIR / 'policies.csv'}")
    print(f"  {RAW_DIR / 'claims.csv'}")
    print(f"  {RAW_DIR / 'payments.csv'}")
    print(f"  {QC_DIR / 'data_quality_injection_log.csv'}")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()