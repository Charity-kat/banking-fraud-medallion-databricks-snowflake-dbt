select card_id, customer_id, card_last4, card_network, status, issued_at
from {{ source('raw','raw_cards') }}
