
  
    

create or replace transient table FRAUD_DW.ANALYTICS_ANALYTICS.dim_customer
    

    
    
    
    
    as (select customer_id, full_name, email, address, risk_tier, dbt_valid_from, dbt_valid_to, (dbt_valid_to is null) as is_current
from FRAUD_DW.ANALYTICS.snap_customers
    )
;


  