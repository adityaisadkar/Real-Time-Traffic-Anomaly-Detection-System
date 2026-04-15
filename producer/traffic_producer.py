import os, json, time, random
from kafka import KafkaProducer
from kafka.errors import NoBrokersAvailable

bootstrap_servers = os.environ.get('KAFKA_BOOTSTRAP_SERVERS', 'localhost:9092')

# Retry logic for Kafka initialization
producer = None
print(f"⏳ Connecting to Kafka at {bootstrap_servers}...")
while producer is None:
    try:
        producer = KafkaProducer(
            bootstrap_servers=bootstrap_servers,
            value_serializer=lambda v: json.dumps(v).encode('utf-8'),
            request_timeout_ms=5000
        )
        print("✅ Producer connected to Kafka!")
    except NoBrokersAvailable:
        print("⚠️ Kafka not ready yet. Retrying in 5 seconds...")
        time.sleep(5)

signals = ["A", "B", "C", "D"]

while True:
    # Randomly simulate a malfunctioning sensor (5% chance)
    is_malfunctioning = random.random() < 0.05
    
    data = {
        "signal_id": random.choice(signals),
        "vehicle_count": random.randint(10, 100) if not is_malfunctioning else -1,
        "avg_speed": random.randint(10, 60),
        "timestamp": time.time() if not is_malfunctioning else time.time() - 20 # Simulate historical/delayed data
    }

    producer.send('traffic-topic', value=data)
    print("Sent:", data)
    time.sleep(1)
