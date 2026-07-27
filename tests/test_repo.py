from core.db import InMemoryDatabase


def test_create_order_returns_id(orders_repository: InMemoryDatabase, point_a, point_b):
    order = orders_repository.create_order(point_a, point_b)
    
    assert order is not None
    assert isinstance(order.id, str)
    assert order.id in orders_repository.orders


def test_get_order_by_id(orders_repository: InMemoryDatabase, standard_order):
    order_id = orders_repository.create_order(standard_order.point_a, standard_order.point_b)
    retrieved_order = orders_repository.get_order_by_id(order_id)
    
    assert retrieved_order is not None
    assert retrieved_order["id"] == order_id
    assert retrieved_order["status"] == "pending_route"
    

def test_update_order_status(orders_repository: InMemoryDatabase, standard_order):
    order_id = orders_repository.create_order(standard_order.point_a, standard_order.point_b)
    
    # Update the order status
    new_status = "in_progress"
    orders_repository.update_order(order_id, {"status": new_status})
    
    updated_order = orders_repository.get_order_by_id(order_id, "assigned")
    assert updated_order["status"] == new_status


