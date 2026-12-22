select merchant_id, merchant_name, category, country, is_high_risk
from {{ source('raw','raw_merchants') }}
