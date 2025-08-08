from src.kafka.consumer.generic_consumer import GenericConsumer
from src.model.order import Order
from src.service.tomato_service import TomatoService


class AddedBeefPattyConsumer(GenericConsumer):
    def __init__(self):
        super().__init__(topic="added-beef-patty")
        self.tomato_service = TomatoService()

    def handle_message(self, record):
        if not record.value:
            return

        order = Order.from_json(record.value.decode("utf-8"))
        self.tomato_service.add_tomato(order)
