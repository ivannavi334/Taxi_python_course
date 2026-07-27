import pytest


@pytest.fixture
def point_a():
    from core.models import Point
    return Point(latitude=0, longitude=0)

@pytest.fixture
def point_b():
    from core.models import Point
    return Point(latitude=2, longitude=2)

@pytest.fixture
def point_c():
    from core.models import Point
    return Point(latitude=1, longitude=1)

@pytest.fixture
def point_d():
    from core.models import Point
    return Point(latitude=4, longitude=4)



@pytest.fixture
def standard_order(point_a, point_b):
    from core.models import Order
    return Order(point_a=point_a, point_b=point_b)

@pytest.fixture
def base_tariff():
    return 200.0

@pytest.fixture
def zero_distance_order():
    from core.models import Order, Point
    return Order(point_a=Point(latitude=0, longitude=0), point_b=Point(latitude=0, longitude=0))

@pytest.fixture
def order_factory():
    from core.models import Order, Point
    def _create_order(lat_a, lon_a, lat_b, lon_b):
        return Order(point_a=Point(latitude=lat_a, longitude=lon_a), point_b=Point(latitude=lat_b, longitude=lon_b))
    return _create_order

@pytest.fixture
def custom_flat_rate_strategy():
    from core.pricing import FlatRateStrategy
    return FlatRateStrategy(flat_rate=250.0)  # Пример кастомного тарифа

@pytest.fixture
def custom_distance_based_strategy():
    from core.pricing import DistanceBasedStrategy
    return DistanceBasedStrategy(basic_tariff=150.0, cost_per_km=75.0)  # Пример кастомного тарифа

@pytest.fixture(params=[200.0, 300.0, 150.0])
def flat_rate_strategy(request):
    from core.pricing import FlatRateStrategy
    return FlatRateStrategy(flat_rate=request.param)


@pytest.fixture(params=[(200.0, 100.0), (150.0, 75.0), (300.0, 50.0)])
def distance_based_strategy(request):
    from core.pricing import DistanceBasedStrategy
    basic_tariff, cost_per_km = request.param
    return DistanceBasedStrategy(basic_tariff=basic_tariff, cost_per_km=cost_per_km)


@pytest.fixture
def sample_points(point_a, point_b, point_c, point_d):
    from core.models import Point
    return {
        "start": point_a,
        "end": point_b,
        "near": point_c,
        "far": point_d,
    }

@pytest.fixture
def sample_orders(sample_points):
    from core.models import Order
    return {
        "common": Order(point_a=sample_points["start"], point_b=sample_points["end"]),
        "near": Order(point_a=sample_points["start"], point_b=sample_points["near"]),
        "far": Order(point_a=sample_points["start"], point_b=sample_points["far"]),
    }

@pytest.fixture
def orders_repository():
    from core.db import InMemoryDatabase
    return InMemoryDatabase()

@pytest.fixture
def filled_orders_repository(orders_repository, sample_orders):
    for idx, order in enumerate(sample_orders):
        orders_repository.add_order(str(idx), {
            "start": {"latitude": order.point_a.latitude, "longitude": order.point_a.longitude},
            "end": {"latitude": order.point_b.latitude, "longitude": order.point_b.longitude},
            "color": "blue",
            "status": "pending_route",
        })
    return orders_repository