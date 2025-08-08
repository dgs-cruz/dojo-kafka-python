from src.kafka.producer.added_tomato_producer import AddedTomatoProducer
from src.model.order import Order


class TomatoService:
    def __init__(self):
        self.added_tomato_producer = AddedTomatoProducer()

    def add_tomato(self, order: Order):
        print(f"Adding tomato to order {order.id}")
        order.tomato = "One slice"
        self.added_tomato_producer.publish(order.id, order)
