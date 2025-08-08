from src.kafka.consumer.generic_consumer import GenericConsumer
from src.model.order import Order
from src.service.cheese_service import CheeseService


class AddedTomatoConsumer(GenericConsumer):
    def __init__(self):
        super().__init__(topic="added-tomato")
        self.cheese_service = CheeseService()

    def handle_message(self, record):
        if not record.value:
            return

        order = Order.from_json(record.value.decode("utf-8"))
        self.cheese_service.add_cheese(order)
