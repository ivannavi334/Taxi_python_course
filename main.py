import requests

from core.models import Point, OSMRResponse
from utils.folium_map import get_folium_map

host = "http://router.project-osrm.org"
service = "route"
version = "v1"
profile = "driving"

point_a = Point(latitude=50.081035, longitude=14.427822)
point_b = Point(latitude=49.449582, longitude=11.082131)
center = Point(latitude=(point_a.latitude + point_b.latitude) / 2,
               longitude=(point_a.longitude + point_b.longitude) / 2)

coordinates = f'{point_a.longitude},{point_a.latitude};{point_b.longitude},{point_b.latitude}'

url = f"{host}/{service}/{version}/{profile}/{coordinates}?overview=full&geometries=geojson"

response = requests.get(url)

data = OSMRResponse.model_validate(response.json())

route = data.routes[0]

folium_map = get_folium_map(
    center=center, 
    markers=[point_a, point_b], 
    path=route.geometry.coordinates, 
    distance=route.distance, 
    duration=route.duration
)
output_file = "map.html"
folium_map.save(output_file)

# print(data.routes[0].geometry.coordinates)
