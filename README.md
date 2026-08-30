# Insurance Claims Data Processing & Reporting

## Project Overview

This project demonstrates an end-to-end insurance claims data processing and reporting workflow using Alteryx, SQL, Power BI, and Excel/CSV data.

The project uses customer, policy, claims, and payment datasets to demonstrate data cleaning, validation, transformation, integration, KPI calculation, business analysis, and interactive reporting.

## Business Problem

Insurance data is maintained across multiple datasets and requires cleaning, validation, and integration before it can be reliably used for analysis and reporting.

The objective of this project is to create a reliable analytical dataset and provide business insights into:

- Claim volume and financial exposure
- Policy performance
- Regional claim trends
- Customer segments
- Claim settlement performance
- Payment activity
- Data quality issues

## Technology Stack

- Excel / CSV
- Alteryx
- SQL
- SQLite
- Power BI
- Python
- Git / GitHub

## Project Workflow

Raw CSV Data  
↓  
Alteryx Data Preparation & Validation  
↓  
Clean Data + QC Exceptions  
↓  
SQLite Database  
↓  
SQL Validation & Business Analysis  
↓  
Power BI Dashboard  
↓  
Business Insights

## Data Processing

Alteryx was used to:

- Clean customer, policy, claims, and payment data
- Apply data quality and business validation rules
- Validate relationships between datasets
- Separate clean records from quality-control exceptions
- Produce analytical datasets for downstream reporting

## SQL Analysis

SQL was used to:

- Validate record counts
- Calculate business KPIs
- Analyze policy performance
- Analyze claim types and claim status
- Analyze regional claim exposure
- Analyze customer segments
- Analyze policy status
- Analyze payment status
- Calculate claim settlement rate
- Calculate claim payment coverage

A total of 10 business questions were analyzed.

## Power BI Dashboard

The Power BI report contains three focused pages:

### 1. Executive Overview

Provides a high-level view of customers, policies, premiums, and claims.
![Executive Overview](screenshots/dashboard_overview.png)

### 2. Claims Performance & Analysis

Focuses on claim types, regional claim exposure, and claim volume by policy type.
![Claims Analysis](screenshots/claims_analysis.png)

### 3. Payments & Policy Analysis

Focuses on premium by policy type, policy status, payment status, and claim settlement performance.
![Payments & Policy](screenshots/payments_policy.png)

## Key Results

- Total Customers: **1,961**
- Total Policies: **2,897**
- Total Premium: **136.22M**
- Total Claims: **4,763**
- Total Claim Amount: **1.052B**
- Total Payments: **593.77M**
- Average Claim Amount: **220,803**
- Claim Settlement Rate: **55.70%**
- Claim Payment Coverage: **61.96%**

## Key Business Insights

- Health policies generated the highest total premium.
- Auto generated the highest claim volume and total claim exposure.
- Life claims had the highest average claim severity.
- North had the highest regional claim exposure.
- Settled claims represented the largest claim-status category.
- Expired policies represented the largest policy-status category.
- Most payment transactions were completed, but pending, failed, and cancelled payments require monitoring.
- Claim settlement rate and payment coverage provide useful indicators of outstanding operational and financial exposure.

Detailed findings are available in:

`documentation/business_insights.md`

## Project Structure

```text
insurance-claims-data-processing-reporting/
│
├── data/
│   ├── raw/
│   ├── processed/
│   └── quality_control/
│
├── alteryx/
│   └── insurance_claims_etl.yxmd
│
├── scripts/
│   ├── generate_raw_data.py
│   ├── profile_raw_data.py
│   ├── validate_relationships.py
│   ├── validate_business_rules.py
│   └── load_to_sqlite.py
│
├── sql/
│   ├── 01_schema/
│   ├── 02_validation/
│   ├── 03_kpis/
│   └── 04_business_questions/
│
├── powerbi/
│   └── Insurance Claims Dashboard.pbix
│
├── documentation/
│   └── business_insights.md
│
├── insurance_claims.db
└── README.md