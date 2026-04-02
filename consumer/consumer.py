from kafka import KafkaConsumer
import json
import psycopg2

# PostgreSQL bağlantısı
conn = psycopg2.connect(
    host="localhost",
    database="test_db",
    user="postgres",
    password="postgres"
)
cursor = conn.cursor()

consumer = KafkaConsumer(
    "user-events",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",
    enable_auto_commit=False,
    group_id=None,
    value_deserializer=lambda x: json.loads(x.decode("utf-8"))
)

print("Consumer başladı...")

for message in consumer:
    event = message.value
    print("gelen event:", event)

    cursor.execute(
        "INSERT INTO events (user_id, action, timestamp) VALUES (%s, %s, %s)",
        (event["user_id"], event["action"], event["timestamp"])
    )
    conn.commit()
