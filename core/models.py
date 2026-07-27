import math
from pydantic import BaseModel, Field
from typing import Any
import random


class Point(BaseModel):
    # Модель точки на карте
    longitude: float = Field(..., description="Долгота точки")
    latitude: float = Field(..., description="Широта точки")

    def __sub__(self, b_point: "Point") -> float:
        earth_radius = 6371  # Радиус Земли в километрах
        # Преобразуем координаты в радианы
        lat1_rad = math.radians(self.latitude)
        lat2_rad = math.radians(b_point.latitude)
        delta_lat = math.radians(b_point.latitude - self.latitude)
        delta_lon = math.radians(b_point.longitude - self.longitude)

        # Формула гаверсинуса для расчета расстояния между двумя точками на сфере
        a = (math.sin(delta_lat / 2) ** 2 +
             math.cos(lat1_rad) * math.cos(lat2_rad) *
             math.sin(delta_lon / 2) ** 2)
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        distance = earth_radius * c
        return distance



class Geometry(BaseModel):
    # Модель геометрии
    type: str = Field(..., description="Тип геометрии")
    coordinates: list[list[float]] = Field(..., description="Список координат маршрута")


class Leg(BaseModel):
    # Модель сегмента маршрута
    steps: list[Any] = Field(..., description="Список шагов маршрута")
    weight: float = Field(..., description="Вес сегмента маршрута")
    summary: str = Field(..., description="Краткое описание сегмента маршрута")
    distance: float = Field(..., description="Расстояние сегмента маршрута")
    duration: float = Field(..., description="Время в пути для сегмента маршрута")
    

class Route(BaseModel):
    # Модель маршрута
    legs: list[Leg] = Field(..., description="Список сегментов маршрута")
    weight_name: str = Field(..., description="Название веса маршрута")
    weight: float = Field(..., description="Вес маршрута")
    distance: float = Field(..., description="Общее расстояние маршрута")
    duration: float = Field(..., description="Общее время в пути для маршрута")
    geometry: Geometry = Field(..., description="Геометрия маршрута")


class Waypoint(BaseModel):
    # Модель контрольной точки маршрута
    hint: str = Field(..., description="Подсказка для контрольной точки")
    distance: float = Field(..., description="Расстояние до контрольной точки")
    name: str = Field(..., description="Название контрольной точки")
    location: tuple[float, float] = Field(..., description="Координаты контрольной точки")


class OSRMResponse(BaseModel):
    # Модель ответа от OSRM API
    code: str = Field(..., description="Код ответа")
    routes: list[Route] = Field(..., description="Список маршрутов")
    waypoints: list[Waypoint] = Field(..., description="Список контрольных точек маршрута")


class Order(BaseModel):
    point_a: Point = Field(..., description="Начальная точка маршрута")
    point_b: Point = Field(..., description="Конечная точка маршрута")

    @property
    def distance(self) -> float:
        # Метод для расчета расстояния между точками A и B
        return self.point_a - self.point_b


class OrderCreateRequest(BaseModel):
    start: Point
    end: Point


class OrderCreateResponse(BaseModel):
    order_id: int
    status: str



class Car(BaseModel):
    order: Order = Field(..., description="Заказ, связанный с автомобилем")
    driver_name: str = Field(..., description="Имя водителя")
    icon: str = Field(..., description="Иконка автомобиля")

    def drive(self):
        """передвигает машину на один шаг врепед"""
        if self.is_finished:
            return  # Если поездка завершена, ничего не делаем
 
        self.__is_started = True
        distance_step = self.__speed / 3600  # Преобразуем скорость из км/ч в км/сек
        self.__covered_distance += distance_step
        self.__finish_time += 1  # Увеличиваем время поездки на 1 секунду

        

    @property
    def is_finished(self) -> bool:
        # Метод для проверки, завершена ли поездка
        return self.__covered_distance >= self.order.distance

    @property
    def speed(self) -> float:
        if self.is_finished or not self.__is_started:
            return 0.0
        speed_change_chance = 0.5
        if random.random() < speed_change_chance:
            self.__speed = random.uniform(30, 200)  # Случайная скорость в км/ч
        
        
        return round(self.__speed, 2)


    def get_progress_bar(self, bar_length: int = 40) -> str:
        """Возвращает строку с прогресс-баром поездки"""
        progress = self.__covered_distance / self.order.distance
        car_position = bar_length - min(int(bar_length * progress), bar_length)
        track = ["-"] * (bar_length + 1)
        track[car_position] = self.icon
        max_icon_length = 4
        progress_bar = "".join(track).ljust(max_icon_length + bar_length)

        return f"🏁 {progress_bar}"

    @property
    def finish_time(self) -> int:
        """Возвращает время, затраченное на поездку в секундах"""
        return self.__finish_time


    __speed: float = 0
    __is_started: bool = False
    __covered_distance: float = 0
    __finish_time: int = 0



class OrderResponse(BaseModel):
    order_id: int = Field(..., description="ID заказа")
    status: str = Field(..., description="Статус заказа")
    