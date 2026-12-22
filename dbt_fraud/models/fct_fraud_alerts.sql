select * from {{ ref('fct_transactions') }} where fraud_decision in ('REVIEW','BLOCKED')
