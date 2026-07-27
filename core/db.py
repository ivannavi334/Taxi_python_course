from typing import Dict

from core.models import Point


class InMemoryDatabase:
    def __init__(self):
        self.orders: Dict[str, Dict] = {}

    def add_order(self, order_id: str, order_data: Dict):
        self.orders[order_id] = order_data

    def get_order_by_id(self, order_id: str) -> Dict:
        return self.orders.get(order_id)

    def update_order(self, order_id: str, order_data: Dict):
        if order_id in self.orders:
            self.orders[order_id].update(order_data)

    def delete_order(self, order_id: str):
        if order_id in self.orders:
            del self.orders[order_id]

    def get_all_orders(self) -> Dict[str, Dict]:
        return self.orders