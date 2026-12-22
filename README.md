# Banking Fraud Medallion Pipeline (Databricks, Snowflake & dbt)

An end-to-end card transaction processing and fraud monitoring data platform built using the Medallion Architecture across **Python**, **Databricks Delta Lake**, **Snowflake**, and **dbt**.

## Architecture

1. **Synthetic Data Generation (Python)**
   - Generates `customers.csv`, `cards.csv`, `merchants.csv`, and `transactions.jsonl` locally.
2. **Bronze & Silver Layers (Databricks Delta Lake)**
   - Ingests raw data from a Databricks Volume into Delta tables.
   - Separates malformed/invalid records into `quarantine_transactions` (**54** rows) from `bronze_transactions` (**3,095** rows).
   - Cleans, enriches, and applies rule-based fraud scoring (velocity, amount spike, and high-risk merchant flags) to produce `silver_transactions_scored` (**3,007** rows) with `APPROVED`, `REVIEW`, and `BLOCKED` decisions.
3. **Cloud Data Warehouse & Governance (Snowflake)**
   - `FRAUD_DW` database with `RAW` and `ANALYTICS` schemas, plus `ELT_WH` and `BI_WH` virtual warehouses.
   - Role-based access control (`ANALYST_ROLE`, `COMPLIANCE_ROLE`) and dynamic PII masking policies (`MASK_EMAIL`, `MASK_CARD_LAST4`).
4. **Gold Layer & Analytics Engineering (dbt)**
   - **SCD Type 2 Snapshot:** `snap_customers` tracks historical changes to customer attributes.
   - **Dimensions & Facts:** `dim_customer`, `dim_card`, `dim_merchant`, `fct_transactions`, and `fct_fraud_alerts`.
   - **Data Quality Test:** `assert_zero_lost_cents` validates that total transaction amounts reconcile between Snowflake `RAW` and the dbt `ANALYTICS` gold layer.

## Tech Stack
- **Data Generation:** Python
- **Lakehouse Processing:** Databricks, PySpark, Delta Lake
- **Data Warehouse & Security:** Snowflake (RBAC, Dynamic Data Masking)
- **Transformation & Testing:** dbt (`dbt-snowflake`)

## Project Structure
```text
banking-fraud-medallion-databricks-snowflake-dbt/
├── generate_data.py
├── dbt_fraud/
│   ├── dbt_project.yml
│   ├── models/
│   │   ├── sources.yml
│   │   ├── dim_customer.sql
│   │   ├── dim_card.sql
│   │   ├── dim_merchant.sql
│   │   ├── fct_transactions.sql
│   │   └── fct_fraud_alerts.sql
│   ├── snapshots/
│   │   └── snap_customers.sql
│   └── tests/
│       └── assert_zero_lost_cents.sql
└── README.md
