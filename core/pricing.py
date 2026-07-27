from abc import ABC, abstractmethod
from random import randint

from core.models import Order, Point


class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""


class FlatRateStrategy(PricingStrategy):
    def __init__(self, flat_rate: float = 200.0):
        self.flat_rate = flat_rate

    def calculate(self, order: Order = None) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""
        return self.flat_rate


class JokeStrategy(PricingStrategy):
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""
        return float(randint(100, 200000))


class DistanceBasedStrategy(PricingStrategy):
    def __init__(self, basic_tariff: float = 200.0, cost_per_km: float = 100.0):
        self.basic_tariff = basic_tariff
        self.cost_per_km = cost_per_km
    
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""
        # Пример простой логики: стоимость пропорциональна расстоянию
        return order.distance * self.cost_per_km + self.basic_tariff  # Предполагаемая стоимость за единицу расстояния

    def _calculate_distance(self, point_a: Point, point_b: Point) -> float:
        # Пример расчета расстояния (можно заменить на более точный метод)
        return ((point_b.longitude - point_a.longitude) ** 2 + (point_b.latitude - point_a.latitude) ** 2) ** 0.5
