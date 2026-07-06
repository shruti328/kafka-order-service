from confluent_kafka.admin import AdminClient, NewTopic
from app.core.config import settings
from app.kafka.topics import ORDER_CREATED_TOPIC

admin = AdminClient(
    {
        "bootstrap.servers": settings.BOOTSTRAP_SERVER
    }
)


def create_topics():

    topic = NewTopic(
        topic=ORDER_CREATED_TOPIC,
        num_partitions=3,
        replication_factor=1
    )

    futures = admin.create_topics([topic])

    for name, future in futures.items():

        try:
            future.result()
            print(f"✅ Topic '{name}' created")

        except Exception:
            print(f"ℹ Topic '{name}' already exists")