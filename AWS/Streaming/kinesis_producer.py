import json
import time
import random
import boto3
from datetime import datetime

kinesis = boto3.client("kinesis", region_name="us-east-1")

STREAM_NAME = "event-stream"

while True:
    event = {
        "user_id": random.randint(1, 100),
        "event_type": random.choice(["click", "view", "purchase"]),
        "timestamp": str(datetime.utcnow())
    }

    kinesis.put_record(
        StreamName=STREAM_NAME,
        Data=json.dumps(event),
        PartitionKey=str(event["user_id"])
    )

    print("Sent:", event)
    time.sleep(2)
