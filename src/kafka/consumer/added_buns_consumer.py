from src.kafka.consumer.generic_consumer import GenericConsumer
from src.model.order import Order
from src.service.burger_service import BurgerService


class AddedBunsConsumer(GenericConsumer):
    def __init__(self):
        super().__init__(topic="added-buns")
        self.burger_service = BurgerService()

    def handle_message(self, record):
        if not record.value:
            return

        order = Order.from_json(record.value.decode("utf-8"))
        self.burger_service.add_beef_patty(order)
