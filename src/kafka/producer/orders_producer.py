from src.kafka.producer.generic_producer import GenericProducer


class OrdersProducer(GenericProducer):
    def __init__(self):
        super().__init__(topic="orders")

    def publish(self, key, value):
        super().publish(
            key=key,
            value=value
        )
