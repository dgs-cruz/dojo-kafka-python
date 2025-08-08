from src.kafka.producer.generic_producer import GenericProducer


class FinishedOrdersProducer(GenericProducer):
    def __init__(self):
        super().__init__(topic="finished-orders")

    def publish(self, key, value):
        super().publish(
            key=key,
            value=value
        )
