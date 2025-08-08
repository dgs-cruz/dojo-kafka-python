from kafka import KafkaProducer

from src.model.order import Order


class GenericProducer:
    def __init__(self, topic):
        self.topic = topic
        self.bootstrap_servers = ["localhost:9092"]
        self.producer = KafkaProducer(bootstrap_servers=self.bootstrap_servers)

    def publish(self, key, value: Order):
        self.producer.send(
            self.topic,
            key=key.encode("utf-8") if key else None,
            value=value.to_json().encode("utf-8") if value else None
        )
        self.producer.flush()
