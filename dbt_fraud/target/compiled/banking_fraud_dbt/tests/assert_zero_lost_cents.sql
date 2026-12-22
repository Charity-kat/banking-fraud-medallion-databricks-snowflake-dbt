with s as (select coalesce(sum(amount),0) as amt from FRAUD_DW.RAW.raw_transactions_scored),
     g as (select coalesce(sum(amount),0) as amt from FRAUD_DW.ANALYTICS_ANALYTICS.fct_transactions)
select * from s cross join g where abs(s.amt - g.amt) > 0.01