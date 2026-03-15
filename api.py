import requests

HEADERS = {"User-Agent": "weather-tool/1.0 github.com/your-username/weather-tool"}

def get_forecast(lat, lng):
    url = "https://api.met.no/weatherapi/locationforecast/2.0/compact"
    response = requests.get(url, params={"lat": lat, "lon": lng}, headers=HEADERS)
    response.raise_for_status()
    return response.json()

