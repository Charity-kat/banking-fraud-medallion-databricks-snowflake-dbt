select transaction_id, card_id, customer_id, merchant_id, amount, currency, tx_ts,
       tx_count_2m, avg_card_amount, velocity_flag, amount_spike_flag, high_risk_merchant_flag, fraud_decision
from {{ source('raw','raw_transactions_scored') }}
