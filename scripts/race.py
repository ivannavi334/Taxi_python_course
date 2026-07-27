import random, time
from core.models import Point, Order, Car
from typing import List


class Race:
    def __init__(self, cars: dict[str, str]):
        self.cars = self.__align_name_length(cars)

    def run(self,
     time_delay: float = 0.5, 
     countdown_seconds: int = 3,):
        """Запускает гонку"""
        cars = self.__generate_cars()
        self.__countdown(cars, seconds=countdown_seconds)

        while not all(car.is_finished for car in cars):
            for car in cars:
                car.drive()
        
            self.__show_race_state(cars, header="ПОГНАЛИИИИИ!!!!!!")
            time.sleep(time_delay)  # Пауза между обновлениями состояния гонки
        self.__show_results(cars)

    @staticmethod
    def __align_name_length(cars: dict[str, str]):
        """Выравнивает длину имени до заданной длины"""
        max_length = max(len(name) for name in cars.keys())
        for racer_name in list(cars.keys()):
            aligned_name = racer_name.ljust(max_length)
            cars[aligned_name] = cars.pop(racer_name)

        
        return cars

    def __generate_cars(
        self,
        point_a_coordinates: tuple[float, float] = (random.uniform(0, 0.0004), random.uniform(0, 0.0004)),
        point_b_coordinates: tuple[float, float] = (random.uniform(0.005, 0.006), random.uniform(0.005, 0.006)),
        ) ->list[Car]:
        
        
        """Генерирует список автомобилей для гонки"""
        
        cars = []
        for driver_name, car_icon in self.cars.items():
            point_a = Point(latitude=point_a_coordinates[0], longitude=point_a_coordinates[1])
            point_b = Point(latitude=point_b_coordinates[0], longitude=point_b_coordinates[1])
            order = Order(point_a=point_a, point_b=point_b)
            car = Car(driver_name=driver_name, icon=car_icon, order=order)
            cars.append(car)
        return cars


    def __show_race_state(self, cars: list[Car], header: str = ""):
        """Отображает состояние гонки"""
        self.__clear_console()
        print("🚕 Гонка такси")
        if header:
            print(header)
            print()

        for index, car in enumerate(cars, start=1):
            end = "🚥 Финиш" if car.is_finished else f"Скорость: {car.speed} км/ч"
            print(f"{index}. {car.driver_name} {car.get_progress_bar()} {end}")
    
    @staticmethod
    def __clear_console():
        """Очищает консоль"""
        print("\033[H\033[J", end="")
    
    
    def __countdown(self, cars: list[Car], seconds: int = 3):
        """Отображает обратный отсчет перед стартом гонки"""
        for second in range(seconds, 0, -1):
            self.__show_race_state(cars, header=f"Старт через {second}...")
            time.sleep(1)


    def __show_results(self, cars: list[Car], header: str = "🏁 Результаты гонки 🏁") -> None:
        """Отображает результаты гонки"""
        self.__clear_console()
        print("🚕 Гонка такси")
        print("🏁 Результаты гонки 🏁")
        print()
        sorted_cars = sorted(cars, key=lambda car: car.finish_time)
        for index, car in enumerate(sorted_cars, start=1):
            print(f"{index}. {car.driver_name} - Пройдено: {car.order.distance:.2f} км")
            print(f"   Время: {car.finish_time} сек")
            