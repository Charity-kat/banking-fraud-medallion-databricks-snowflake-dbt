{% snapshot snap_customers %}
{{ config(target_database='FRAUD_DW', target_schema='ANALYTICS', unique_key='customer_id', strategy='check', check_cols=['full_name','email','address','risk_tier']) }}
select customer_id, full_name, email, address, risk_tier, created_at from {{ source('raw','raw_customers') }}
{% endsnapshot %}
