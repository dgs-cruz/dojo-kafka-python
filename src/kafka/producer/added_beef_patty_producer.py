from src.kafka.producer.generic_producer import GenericProducer


class AddedBeefPattyProducer(GenericProducer):
    def __init__(self):
        super().__init__(topic="added-beef-patty")

    def publish(self, key, value):
        super().publish(
            key=key,
            value=value
        )
