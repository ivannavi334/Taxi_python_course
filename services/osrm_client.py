import requests
import asyncio

from core.models import OSRMResponse, Point


HOST = "http://router.project-osrm.org"
SERVICE = "route"
VERSION = "v1"
PROFILE = "driving"

def fetch_route(start: Point, end: Point) -> OSRMResponse:
    coordinates = f'{start.longitude},{start.latitude};{end.longitude},{end.latitude}'
    url = f"{HOST}/{SERVICE}/{VERSION}/{PROFILE}/{coordinates}?overview=full&geometries=geojson"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = OSRMResponse.model_validate(response.json())
    if not data.routes:
        raise ValueError("OSRM вернул пустой список маршрутов")

    return data
    


