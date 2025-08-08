from src.kafka.consumer.generic_consumer import GenericConsumer
from src.model.order import Order
from src.service.order_service import OrderService


class FinishedOrdersConsumer(GenericConsumer):
    def __init__(self):
        super().__init__(topic="finished-orders")
        self.order_service = OrderService()

    def handle_message(self, record):
        if not record.value:
            return

        order = Order.from_json(record.value.decode("utf-8"))
        self.order_service.finish_order(order)
