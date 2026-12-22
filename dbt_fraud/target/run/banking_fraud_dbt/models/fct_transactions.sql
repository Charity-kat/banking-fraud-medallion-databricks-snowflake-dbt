
  
    

create or replace transient table FRAUD_DW.ANALYTICS_ANALYTICS.fct_transactions
    

    
    
    
    
    as (select transaction_id, card_id, customer_id, merchant_id, amount, currency, tx_ts,
       tx_count_2m, avg_card_amount, velocity_flag, amount_spike_flag, high_risk_merchant_flag, fraud_decision
from FRAUD_DW.RAW.raw_transactions_scored
    )
;


  