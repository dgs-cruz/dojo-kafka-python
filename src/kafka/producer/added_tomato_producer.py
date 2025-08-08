from src.kafka.producer.generic_producer import GenericProducer


class AddedTomatoProducer(GenericProducer):
    def __init__(self):
        super().__init__(topic="added-tomato")

    def publish(self, key, value):
        super().publish(
            key=key,
            value=value
        )
