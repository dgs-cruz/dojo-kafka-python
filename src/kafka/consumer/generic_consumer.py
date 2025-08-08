from kafka import KafkaConsumer


class GenericConsumer:
    def __init__(self, topic):
        self.bootstrap_servers = ['localhost:9092']
        self.topic = topic
        self.consumer = KafkaConsumer(
            self.topic,
            bootstrap_servers=self.bootstrap_servers,
            auto_offset_reset='latest',
            enable_auto_commit=False
        )
        self.consumer.subscribe(topics=[topic])

    def handle_message(self, record):
        raise NotImplementedError("Subclasses should implement this method to handle messages.")

    def consume(self):
        while True:
            msg = self.consumer.poll(timeout_ms=1000)
            if msg:
                for tp, records in msg.items():
                    for record in records:
                        self.handle_message(record)
