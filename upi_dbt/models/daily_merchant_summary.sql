select
    date(txn_time) as txn_date,
    merchant_type,
    count(*) as total_txns,
    count(*) filter (where status = 'FAILED') as failed_txns,
    sum(amount) filter (where status = 'SUCCESS') as success_amount
from {{ ref('stg_transactions') }}
group by 1, 2