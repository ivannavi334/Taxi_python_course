import folium


def get_folium_map(
    center: Point, 
    markers: list[Point], 
    path:list[list[float]],  
    distance: float,
    duration: float,
    zoom_level: int = 15,
) -> folium.Map:
    """
    Создает карту с использованием Folium.

    :param center: Центр карты (Point)
    :param markers: Список точек для отображения на карте (list[Point])
    :param path: Список координат для отображения маршрута (list[list[float]])
    :param distance: Расстояние маршрута (float)
    :param duration: Продолжительность поездки (float)
    :param zoom_level: Уровень масштабирования карты (int)
    :return: Объект карты Folium
    """
    # Создаем карту с указанным центром и уровнем масштабирования
    m = folium.Map(location=[center.latitude, center.longitude], zoom_start=zoom_level)

    # Добавляем маркеры на карту
    for idx, pt in enumerate(markers):
        label = "Начало поездки" if idx == 0 else "Конец поездки"
        color = "green" if idx == 0 else "red"
        folium.Marker(
            location=[pt.latitude, pt.longitude],
            popup=label,
            icon=folium.Icon(color=color)
        ).add_to(m)

    popup_html = (
        f"<b>Расстояние:</b> {distance:.1f} м<br>"
        f"<b>Время:</b> {duration:.1f} сек (~{duration/60:.1f} мин)"
    )
    popup = folium.Popup(popup_html, max_width=300)

    # OSRM возвращает координаты в формате [долгота, широта], а Folium требует [широта, долгота]
    path_latlon = [[lat, lon] for lon, lat in path]

    line = folium.PolyLine(
        locations=path_latlon,
        color="blue",
        weight=5,
        popup=popup,
    ).add_to(m)
    
    
    
    return m
