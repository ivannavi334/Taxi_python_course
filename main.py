import asyncio
import os
import sys
from contextlib import suppress
from pathlib import Path

from core.models import Point
from services.osrm_client import fetch_route
from utils.folium_map import draw_route, add_marker, get_folium_map, enable_auto_refresh
from utils.geo import build_cumulative_lengths, position_at_distance


DEFAULT_ORDERS = [
    (1, Point(latitude=50.1870, longitude=14.3210), Point(latitude=50.2810, longitude=14.4290), "blue"),
    (2, Point(latitude=50.0756, longitude=14.4578), Point(latitude=50.3649, longitude=14.4973), "red"),
    (3, Point(latitude=50.2040, longitude=14.4890), Point(latitude=50.1900, longitude=14.4240), "green"),
    (4, Point(latitude=50.3040, longitude=14.4870), Point(latitude=50.1400, longitude=14.3240), "orange"),
]


def clear_screen() -> None:
    if os.name == "nt":
        os.system("cls")
    else:
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()


async def simulate_driver(start: Point, end: Point, shared_state: dict, order_id: str, color: str = "blue"):
    try:
        data = await asyncio.to_thread(fetch_route, start, end)
        route = data.routes[0]  # Берем первый маршрут из ответа OSRM
    except Exception as exc:
        shared_state[order_id]["status"] = "route_error"
        shared_state[order_id]["error"] = str(exc)
        return

    cum_lengths = build_cumulative_lengths(route.geometry.coordinates)
    total_distance = cum_lengths[-1]

    speed_m_s = 200 # скорость в метрах в секунду
    progress = 0.0

    shared_state[order_id] = {
        "geometry": route.geometry.coordinates,
        "cum_lengths": cum_lengths,
        "total_distance": total_distance,
        "progress": progress,
        "duration": route.duration,
        "start": start,
        "end": end,
        "color": color,
        "eta": route.duration,
        "finished": False,
        "status": "in_progress",
    }

    while progress < total_distance:
        await asyncio.sleep(1)  # Ждем 1 секунду
        progress += speed_m_s

        eta = max(0, (total_distance - progress) / speed_m_s)

        shared_state[order_id]["progress"] = min(progress, total_distance)
        shared_state[order_id]["eta"] = eta

    shared_state[order_id]["finished"] = True
    shared_state[order_id]["progress"] = total_distance
    shared_state[order_id]["eta"] = 0


async def render_progress_and_map(shared_state: dict):
    await asyncio.sleep(1)  # Ждем немного, чтобы дать время первым обновлениям состояния
    
    map_path = "live_map.html"
    map_temp_path = Path(f"{map_path}.tmp")
    map_refresh_seconds = 2
    while True:
        finished_orders = [
            oid for oid, info in shared_state.items()
            if info.get("finished") is True
        ]
        for oid in finished_orders:
            shared_state.pop(oid, None)
        
        
        
        if not shared_state:
            await asyncio.sleep(1)
            continue
        
       
        # Создаем карту с текущими позициями водителей
        center = Point(latitude=50.1893488, longitude=14.4223569)  # Центр карты (Прага)
        folium_map = get_folium_map(center=center, zoom_level=10)

        for order_id, state in shared_state.items():
            if state.get("geometry"):
                draw_route(
                    m=folium_map,
                    path=state["geometry"],
                    distance=state["total_distance"],
                    duration=state["duration"],
                    color=state["color"],
                )

            add_marker(folium_map, state["start"], label=f"Начало заказа {order_id}", color="green", icon="play")
            add_marker(folium_map, state["end"], label=f"Конец заказа {order_id}", color="red", icon="stop")

            if state.get("geometry"):
                lat, lon = position_at_distance(state["geometry"], state["cum_lengths"], state["progress"])
                add_marker(
                    folium_map,
                    Point(latitude=lat, longitude=lon),
                    label=f"Водитель заказа {order_id}",
                    color="black",
                    icon="car",
                )

            if state.get("progress", 0) >= state.get("total_distance", 0):
                finished_orders.append(order_id)
            
        # Автообновление HTML полезно при открытии карты напрямую через file://
        enable_auto_refresh(folium_map, interval_seconds=map_refresh_seconds)
        folium_map.save(map_temp_path)
        Path(map_temp_path).replace(map_path)

        
    
    
        await asyncio.sleep(1)


async def run_orders(shared_state: dict, orders: list[tuple[int, Point, Point, str]]) -> None:
    tasks = [
        simulate_driver(
            start=start,
            end=end,
            shared_state=shared_state,
            order_id=str(order_id),
            color=color,
        )
        for order_id, start, end, color in orders
    ]
    await asyncio.gather(*tasks)
    
