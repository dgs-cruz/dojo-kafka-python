from flask import Blueprint, jsonify

from src.service.order_service import OrderService

order_bp = Blueprint("order_bp", __name__)
order_service = OrderService()


@order_bp.route("/orders", methods=["POST"])
def receive_order():
    order = order_service.make_order()
    return jsonify({"order": order.to_string()}), 200
