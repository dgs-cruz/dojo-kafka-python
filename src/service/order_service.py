from src.kafka.producer.orders_producer import OrdersProducer
from src.model.order import Order


class OrderService:
    def __init__(self):
        self.order_producer = OrdersProducer()

    def make_order(self):
        order = Order.create()
        self.order_producer.publish(key=order.id, value=order)
        return order

    @staticmethod
    def finish_order(order: Order):
        print(f"Order finished: {order.pretty()}")
