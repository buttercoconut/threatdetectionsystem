# Placeholder for RabbitMQ integration
# In production, this would publish alerts to RabbitMQ for downstream consumers

import pika
import json
from ..config import settings

# RabbitMQ connection parameters (example)
RABBITMQ_URL = "amqp://guest:guest@localhost:5672/"

connection = pika.BlockingConnection(pika.URLParameters(RABBITMQ_URL))
channel = connection.channel()

# Declare exchange and queue
channel.exchange_declare(exchange="alerts", exchange_type="fanout")
channel.queue_declare(queue="alert_queue")
channel.queue_bind(exchange="alerts", queue="alert_queue")

# Function to publish an alert
def publish_alert(alert: dict):
    channel.basic_publish(
        exchange="alerts",
        routing_key="",
        body=json.dumps(alert).encode("utf-8")
    )

# Example usage
if __name__ == "__main__":
    sample_alert = {
        "alert_id": "alert_123",
        "event_id": "event_456",
        "rule_id": "rule_789",
        "severity": 5,
        "message": "Sample alert"
    }
    publish_alert(sample_alert)
    print("Alert published to RabbitMQ")
