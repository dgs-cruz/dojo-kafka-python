from src.kafka.producer.added_buns_producer import AddedBunsProducer
from src.model.order import Order


class BunService:
    def __init__(self):
        self.added_buns_producer = AddedBunsProducer()

    def add_bun(self, order: Order):
        print(f"Adding bun to order {order.id}")
        order.bun = "brioche_bun"
        self.added_buns_producer.publish(order.id, order)
