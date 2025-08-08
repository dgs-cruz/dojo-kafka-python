from src.kafka.consumer.generic_consumer import GenericConsumer
from src.model.order import Order
from src.service.bun_service import BunService


class OrdersConsumer(GenericConsumer):
    def __init__(self):
        super().__init__(topic="orders")
        self.bun_service = BunService()

    def handle_message(self, record):
        if not record.value:
            return

        order = Order.from_json(record.value.decode("utf-8"))
        self.bun_service.add_bun(order)

