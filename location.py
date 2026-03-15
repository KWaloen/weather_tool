import geocoder
import requests

HEADERS = {"User-Agent": "weather-tool/1.0 github.com/your-username/weather-tool"}

def get_location(city=None):
    if city:
        response = requests.get(
            "https://nominatim.openstreetmap.org/search",
            params={"q": city, "format": "json", "limit": 1},
            headers=HEADERS,
        )
        response.raise_for_status()
        results = response.json()
        if not results:
            raise ValueError(f"Could not find location for: {city}")
        result = results[0]
        display = result.get("display_name", city).split(",")
        resolved_city = display[0].strip()
        country = display[-1].strip()
        return float(result["lat"]), float(result["lon"]), resolved_city, country
    g = geocoder.ip("me")
    lat, lng = g.latlng
    return lat, lng, g.city, g.country