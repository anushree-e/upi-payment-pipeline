import json
import random
import time
from datetime import datetime

from kafka import KafkaProducer

producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

merchants = ["grocery", "fuel", "food", "travel", "electronics"]
txn_id = 0

while True:
    txn_id += 1
    payment = {
        "txn_id": txn_id,
        "user_id": f"user{random.randint(1, 500)}@upi",
        "merchant_type": random.choice(merchants),
        "amount": round(random.uniform(10, 5000), 2),
        "txn_time": datetime.now().isoformat(timespec="seconds"),
        "status": random.choices(["SUCCESS", "FAILED"], weights=[95, 5])[0],
    }
    producer.send("payments", payment)
    print("Sent:", payment)
    time.sleep(1)