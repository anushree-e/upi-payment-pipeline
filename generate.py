import csv
import random
from datetime import datetime, timedelta

# Fake users, shop types and a start date
users = [f"user{i}@upi" for i in range(1, 501)]
merchants = ["grocery", "fuel", "food", "travel", "electronics"]
start = datetime(2026, 12, 1)

# Create 10,000 fake payments
rows = []
for i in range(1, 10001):
    rows.append({
        "txn_id": i,
        "user_id": random.choice(users),
        "merchant_type": random.choice(merchants),
        "amount": round(random.uniform(10, 5000), 2),
        "txn_time": start + timedelta(seconds=random.randint(0, 2_000_000)),
        "status": random.choices(["SUCCESS", "FAILED"], weights=[95, 5])[0],
    })

# Add messy data on purpose, to clean later
rows += random.sample(rows, 200)          # duplicates
for row in random.sample(rows, 100):
    row["amount"] = ""                    # missing values

# Save everything to a CSV file
with open("transactions.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print(len(rows), "rows written")