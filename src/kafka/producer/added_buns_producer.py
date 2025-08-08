from src.kafka.producer.generic_producer import GenericProducer


class AddedBunsProducer(GenericProducer):
    def __init__(self):
        super().__init__(topic="added-buns")

    def publish(self, key, value):
        super().publish(
            key=key,
            value=value
        )
