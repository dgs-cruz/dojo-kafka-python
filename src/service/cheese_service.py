from src.kafka.producer.added_cheese_producer import AddedCheeseProducer
from src.model.order import Order


class CheeseService:
    def __init__(self):
        self.added_cheese_producer = AddedCheeseProducer()

    def add_cheese(self, order: Order):
        print(f"Adding cheese to order {order.id}")
        order.cheese = "Buffalo mozzarella"
        self.added_cheese_producer.publish(order.id, order)
