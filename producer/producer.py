
from kafka import KafkaProducer
import json
import time
import random

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
)

actions = ["login", "logout", "purchase", "page_view"]

while True:
    event = {
        "user_id": random.randint(1, 100),
        "action": random.choice(actions),
        "timestamp": time.time()
    }

    producer.send("user-events", event)
    producer.flush() 
    print("event gönderildi:", event)

    time.sleep(2)

