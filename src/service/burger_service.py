from src.kafka.producer.added_beef_patty_producer import AddedBeefPattyProducer
from src.model.order import Order


class BurgerService:
    def __init__(self):
        self.added_beef_patty_producer = AddedBeefPattyProducer()

    def add_beef_patty(self, order: Order):
        print(f"Adding beef patty to order {order.id}")
        order.burger = "Flank steak patty"
        self.added_beef_patty_producer.publish(order.id, order)
