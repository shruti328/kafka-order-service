from confluent_kafka import Producer
import json

from app.core.config import settings

producer = Producer(
    {
        "bootstrap.servers": settings.BOOTSTRAP_SERVER
    }
)


def delivery_report(err, msg):

    if err:

        print("Delivery Failed:", err)

    else:

        print(
            f"Message sent to "
            f"{msg.topic()} "
            f"Partition {msg.partition()} "
            f"Offset {msg.offset()}"
        )


def publish(topic: str, data: dict):

    producer.produce(
        topic,
        value=json.dumps(data).encode(),
        callback=delivery_report
    )

    producer.flush()