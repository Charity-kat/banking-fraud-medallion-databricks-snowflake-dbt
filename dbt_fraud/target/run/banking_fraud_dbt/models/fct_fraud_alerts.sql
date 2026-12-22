
  
    

create or replace transient table FRAUD_DW.ANALYTICS_ANALYTICS.fct_fraud_alerts
    

    
    
    
    
    as (select * from FRAUD_DW.ANALYTICS_ANALYTICS.fct_transactions where fraud_decision in ('REVIEW','BLOCKED')
    )
;


  