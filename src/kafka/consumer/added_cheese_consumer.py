from src.kafka.consumer.generic_consumer import GenericConsumer
from src.model.order import Order
from src.service.bacon_service import BaconService


class AddedCheeseConsumer(GenericConsumer):
    def __init__(self):
        super().__init__(topic="added-cheese")
        self.bacon_service = BaconService()

    def handle_message(self, record):
        if not record.value:
            return

        order = Order.from_json(record.value.decode("utf-8"))
        self.bacon_service.add_bacon(order)
