from abc import ABC, abstractmethod
from random import randint

from core.models import Order


class PricingStrategy(ABC):
    @abstractmethod
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""


class FlatRateStrategy(PricingStrategy):
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""
        return 200.0


class JokeStrategy(PricingStrategy):
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""
        return float(randint(100, 200000))


class DistanceBasedStrategy(PricingStrategy):
    def calculate(self, order: Order) -> float:
        """Рассчитывает стоимость заказа на основе стратегии ценообразования"""
        # Пример простой логики: стоимость пропорциональна расстоянию
        basic_tariff = 200
        return order.distance * 100 + basic_tariff  # Предполагаемая стоимость за единицу расстояния

    def _calculate_distance(self, point_a: Point, point_b: Point) -> float:
        # Пример расчета расстояния (можно заменить на более точный метод)
        return ((point_b.longitude - point_a.longitude) ** 2 + (point_b.latitude - point_a.latitude) ** 2) ** 0.5
