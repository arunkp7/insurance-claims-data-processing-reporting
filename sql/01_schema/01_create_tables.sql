-- ============================================================
-- Insurance Claims Data Processing & Reporting
-- Step 08.01 - Create Database Tables
-- ============================================================

PRAGMA foreign_keys = ON;

-- ------------------------------------------------------------
-- Customers
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS customers (
    customer_id       TEXT PRIMARY KEY,
    customer_name     TEXT,
    gender            TEXT,
    date_of_birth     TEXT,
    city              TEXT,
    region            TEXT,
    customer_segment  TEXT,
    registration_date TEXT
);

-- ------------------------------------------------------------
-- Policies
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS policies (
    policy_id         TEXT PRIMARY KEY,
    customer_id       TEXT,
    policy_type       TEXT,
    policy_start_date TEXT,
    policy_end_date   TEXT,
    premium_amount    REAL,
    policy_status     TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- ------------------------------------------------------------
-- Claims
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS claims (
    claim_id        TEXT PRIMARY KEY,
    policy_id       TEXT,
    customer_id     TEXT,
    claim_date      TEXT,
    claim_type      TEXT,
    claim_amount    REAL,
    claim_status    TEXT,
    settlement_date TEXT,
    description     TEXT,
    FOREIGN KEY (policy_id) REFERENCES policies(policy_id),
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

-- ------------------------------------------------------------
-- Payments
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS payments (
    payment_id     TEXT PRIMARY KEY,
    claim_id       TEXT,
    payment_date   TEXT,
    payment_amount REAL,
    payment_status TEXT,
    payment_method TEXT,
    FOREIGN KEY (claim_id) REFERENCES claims(claim_id)
);