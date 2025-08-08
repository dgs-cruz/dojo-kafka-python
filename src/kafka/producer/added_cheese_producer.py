from src.kafka.producer.generic_producer import GenericProducer


class AddedCheeseProducer(GenericProducer):
    def __init__(self):
        super().__init__(topic="added-cheese")

    def publish(self, key, value):
        super().publish(
            key=key,
            value=value
        )
