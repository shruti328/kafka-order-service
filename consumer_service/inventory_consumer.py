from confluent_kafka import Consumer
import json

consumer = Consumer(
    {
        "bootstrap.servers": "localhost:9092",
        "group.id": "inventory-service",
        "auto.offset.reset": "earliest",
    }
)

consumer.subscribe(["order-created"])

print("📦 Inventory Service Started")

while True:

    msg = consumer.poll(1)

    if msg is None:
        continue

    if msg.error():
        continue

    order = json.loads(msg.value().decode())

    print(
        f"📦 Reducing inventory for {order['product']} "
        f"(Quantity: {order['quantity']})"
    )