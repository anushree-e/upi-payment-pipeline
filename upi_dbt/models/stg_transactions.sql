select distinct on (txn_id)
    txn_id,
    user_id,
    merchant_type,
    amount,
    txn_time,
    status,
    amount is null as is_amount_missing
from {{ source('raw', 'raw_transactions') }}
order by txn_id