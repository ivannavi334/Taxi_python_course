from core.models import Point



def build_cumulative_lengths(geometry):
    """
    Возвращает список накопленных длин вдоль маршрута.
    geometry — список координат [[lon, lat], ...]
    """
    if not geometry or len(geometry) < 2:
        return [0.0]

    cum = [0.0]
    total = 0.0
    for (lon1, lat1), (lon2, lat2) in zip(geometry[:-1], geometry[1:]):
        seg = (Point(latitude=lat1, longitude=lon1) - Point(latitude=lat2, longitude=lon2)) * 1000
        total += seg
        cum.append(total)
    return cum


def position_at_distance(geometry, cum_lengths, distance_m):
    """
    Возвращает точку [lat, lon], находящуюся на заданном расстоянии вдоль маршрута.
    Если distance_m больше общей длины — возвращает последнюю точку.
    """
    if not geometry:
        raise ValueError("geometry пустая")

    total = cum_lengths[-1]
    if distance_m <= 0:
        lon, lat = geometry[0]
        return lat, lon
    if distance_m >= total:
        lon, lat = geometry[-1]
        return lat, lon

    for i in range(len(cum_lengths) - 1):
        if cum_lengths[i] <= distance_m <= cum_lengths[i + 1]:
            lon1, lat1 = geometry[i]
            lon2, lat2 = geometry[i + 1]
            seg_len = cum_lengths[i + 1] - cum_lengths[i]
            if seg_len == 0:
                return lat2, lon2
            frac = (distance_m - cum_lengths[i]) / seg_len
            lat = lat1 + (lat2 - lat1) * frac
            lon = lon1 + (lon2 - lon1) * frac
            return lat, lon