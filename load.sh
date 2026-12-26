python generate.py

docker compose exec -T postgres psql -U postgres -d upi_db -c "
CREATE TABLE IF NOT EXISTS raw_transactions (
  txn_id INTEGER, user_id TEXT, merchant_type TEXT,
  amount NUMERIC(10,2), txn_time TIMESTAMP, status TEXT);
TRUNCATE raw_transactions;"

docker compose exec -T postgres psql -U postgres -d upi_db \
  -c "COPY raw_transactions FROM STDIN WITH (FORMAT csv, HEADER)" < transactions.csv