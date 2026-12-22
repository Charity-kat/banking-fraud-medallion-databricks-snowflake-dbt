
  
    

create or replace transient table FRAUD_DW.ANALYTICS_ANALYTICS.dim_card
    

    
    
    
    
    as (select card_id, customer_id, card_last4, card_network, status, issued_at
from FRAUD_DW.RAW.raw_cards
    )
;


  