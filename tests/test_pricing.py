from core.models import Point, Order
from core.pricing import FlatRateStrategy, DistanceBasedStrategy

def test_flat_rate_pricing(standard_order, flat_rate_strategy, base_tariff):
    price = flat_rate_strategy.calculate(standard_order)
    assert price == base_tariff


def test_distance_based_for_zero_distance(zero_distance_order, distance_based_strategy, base_tariff):
    assert distance_based_strategy.calculate(zero_distance_order) == base_tariff

def test_distance_based_grows_with_distance(sample_orders, distance_based_strategy, base_tariff):
    price_short = distance_based_strategy.calculate(sample_orders["near"])
    price_long = distance_based_strategy.calculate(sample_orders["far"])

    assert price_short < price_long <= base_tariff  # Проверяем, что цена для ближнего заказа меньше, чем для дальнего