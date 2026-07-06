from confluent_kafka import Consumer
import json

BOOTSTRAP_SERVER = "localhost:9092"

consumer = Consumer(
    {
        "bootstrap.servers": BOOTSTRAP_SERVER,
        "group.id": "email-service",
        "auto.offset.reset": "earliest",
    }
)

consumer.subscribe(["order-created"])


def start_consumer():

    print("📧 Email Service Started...")

    while True:

        msg = consumer.poll(1.0)

        if msg is None:
            continue

        if msg.error():
            print(msg.error())
            continue

        event = json.loads(msg.value().decode())

        print("\n==============================")
        print("📧 EMAIL SERVICE")
        print("==============================")
        print(f"Event      : {event['event']}")
        print(f"Order ID   : {event['order_id']}")
        print(f"Customer   : {event['customer']}")
        print(f"Product    : {event['product']}")
        print(f"Quantity   : {event['quantity']}")
        print(f"Amount     : {event['amount']}")
        print("📨 Sending confirmation email...")
        print("==============================\n")