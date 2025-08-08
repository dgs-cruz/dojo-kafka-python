import threading

from flask import Flask

from src.controller.order_controller import order_bp
from src.kafka.consumer.added_beef_patty_consumer import AddedBeefPattyConsumer
from src.kafka.consumer.added_buns_consumer import AddedBunsConsumer
from src.kafka.consumer.added_cheese_consumer import AddedCheeseConsumer
from src.kafka.consumer.added_tomato_consumer import AddedTomatoConsumer
from src.kafka.consumer.finished_orders_consumer import FinishedOrdersConsumer
from src.kafka.consumer.orders_consumer import OrdersConsumer


class OrderAPI:
    def __init__(self):
        self.app = Flask(__name__)
        self.app.register_blueprint(order_bp)

        # Put your consumer instances below
        self.consumers = [
            FinishedOrdersConsumer(),
            OrdersConsumer(),
            AddedBunsConsumer(),
            AddedBeefPattyConsumer(),
            AddedTomatoConsumer(),
            AddedCheeseConsumer()
        ]

    def start_consumer(self):
        for consumer in self.consumers:
            thread = threading.Thread(target=consumer.consume, daemon=True)
            thread.start()

    def run(self):
        self.app.run(debug=False)


if __name__ == '__main__':
    api = OrderAPI()
    api.start_consumer()
    api.run()
