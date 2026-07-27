import folium
from branca.element import Element
from core.models import Point


def get_folium_map(center: Point, zoom_level: int = 15) -> folium.Map:
    return folium.Map(location=[center.latitude, center.longitude], zoom_start=zoom_level)


def draw_route(m: folium.Map,
               path: list[list[float]],
               distance: float,
               duration: float,
               color: str = "blue"
               ) -> None:
    """Добавляет маршрут на существующую карту"""

    popup_html = (
        f"<b>Расстояние:</b> {distance:.1f} м<br>"
        f"<b>Время:</b> {duration:.1f} сек (~{duration/60:.1f} мин)"
    )
    popup = folium.Popup(popup_html, max_width=300)

    # OSRM возвращает координаты в формате [долгота, широта], а Folium требует [широта, долгота]
    path_latlon = [[lat, lon] for lon, lat in path]

    folium.PolyLine(
        locations=path_latlon,
        color=color,
        weight=5,
        popup=popup,
    ).add_to(m)

def add_marker(m: folium.Map, pt: Point, label: str, color: str = "blue", icon: str = "info-sign") -> None:
    """Добавляет маркер на карту"""
    folium.Marker(draggable=True, 
    location=[pt.latitude, pt.longitude], 
    popup=label, icon=folium.Icon(color=color, icon=icon)).add_to(m)


def enable_auto_refresh(m: folium.Map, interval_seconds: int) -> None:
    """Добавляет автообновление страницы карты для открытия файла напрямую (file://)."""
    if interval_seconds <= 0:
        return

    meta_refresh = Element(
        f'<meta http-equiv="refresh" content="{interval_seconds}">'
    )
    m.get_root().header.add_child(meta_refresh)
