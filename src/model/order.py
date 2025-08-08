from dataclasses import dataclass
import uuid
import json


@dataclass
class Order:
    id: str
    bun: str = None
    burger: str = None
    tomato: str = None
    cheese: str = None
    bacon: str = None

    @staticmethod
    def create():
        return Order(id=str(uuid.uuid4()))

    def to_json(self):
        return json.dumps(self.__dict__)

    @staticmethod
    def from_json(data):
        return Order(**json.loads(data))

    def to_string(self):
        data = {k: v for k, v in self.__dict__.items() if v is not None}
        return json.dumps(data)

    def pretty(self):
        data = {k: v for k, v in self.__dict__.items() if v is not None}
        return json.dumps(data, indent=4)
