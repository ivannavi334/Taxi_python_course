from typing import Type


from .pricing import DistanceBasedStrategy, FlatRateStrategy, PricingStrategy, JokeStrategy

from .models import Order, Point

from .config import Settings


strategy_map: dict[str, Type[PricingStrategy]] = {

    "flat_rate": FlatRateStrategy, 

    "default": DistanceBasedStrategy,

    "joke": JokeStrategy

}



if __name__ == "__main__":

    point_a = Point(latitude=50.081035, longitude=14.427822)

    point_b = Point(latitude=49.449582, longitude=11.082131)

    order = Order(point_a=point_a, point_b=point_b)


    settings = Settings(pricing_strategy_name="flat_rate")  # Можно изменить на "flat_rate" или "default" для тестирования других стратегий
    
    
    pricing_strategy_class = strategy_map.get(
        settings.pricing_strategy_name,
        strategy_map["default"],
    )

    price = pricing_strategy_class().calculate(order)

    print(f"Стоимость заказа: {price}")

