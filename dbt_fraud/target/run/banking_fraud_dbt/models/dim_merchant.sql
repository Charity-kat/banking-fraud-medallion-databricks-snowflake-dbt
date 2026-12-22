
  
    

create or replace transient table FRAUD_DW.ANALYTICS_ANALYTICS.dim_merchant
    

    
    
    
    
    as (select merchant_id, merchant_name, category, country, is_high_risk
from FRAUD_DW.RAW.raw_merchants
    )
;


  