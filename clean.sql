-- 1. Raw layer: data exactly as received
CREATE TABLE raw_transactions (
    txn_id        INTEGER,
    user_id       TEXT,
    merchant_type TEXT,
    amount        NUMERIC(10,2),
    txn_time      TIMESTAMP,
    status        TEXT
);

-- Load transactions.csv into raw_transactions before the next step

-- 2. Clean layer: one row per payment, missing amounts flagged
CREATE TABLE clean_transactions AS
SELECT DISTINCT ON (txn_id)
    txn_id,
    user_id,
    merchant_type,
    amount,
    txn_time,
    status,
    amount IS NULL AS is_amount_missing
FROM raw_transactions
ORDER BY txn_id;