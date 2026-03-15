import sys
from datetime import datetime, timezone
from location import get_location
from api import get_forecast
from parse import parse_forecast
from render import render_entries

def run_weather_tool(city=None, today_only=False):
    lat, lng, resolved_city, country = get_location(city)
    raw = get_forecast(lat, lng)
    entries = parse_forecast(raw)

    if today_only:
        today = datetime.now(timezone.utc).date()
        entries = [e for e in entries if e.essential.time.date() == today]
    else:
        cutoff = sorted({e.essential.time.date() for e in entries})[:3]
        entries = [e for e in entries if e.essential.time.date() in cutoff]

    render_entries(entries, resolved_city, country)


def main():
    args = sys.argv[1:]
    today_only = "now" in args
    city_arg = next((a for a in args if a != "now"), None)
    run_weather_tool(city_arg, today_only)


if __name__ == "__main__":
    main()