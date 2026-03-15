from location import get_location
from api import get_forecast
from parse import parse_forecast
from render import render_entries

def run_weather_tool():
    lat, lng, city, country = get_location()
    raw = get_forecast(lat, lng)
    entries = parse_forecast(raw)
    render_entries(entries, city, country)


if __name__ == "__main__":
    run_weather_tool()