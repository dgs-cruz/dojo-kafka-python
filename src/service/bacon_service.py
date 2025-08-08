from src.kafka.producer.finished_orders_producer import FinishedOrdersProducer
from src.model.order import Order


class BaconService:
    def __init__(self):
        self.finish_producer = FinishedOrdersProducer()

    def add_bacon(self, order: Order):
        print(f"Adding bacon to order {order.id}")
        order.bacon = "Bacon strips"
        self.finish_producer.publish(order.id, order)
