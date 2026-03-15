# weather_tool

A terminal weather forecast tool powered by the [YR/MET Norway API](https://api.met.no/). Displays hourly forecasts with temperature, conditions, precipitation, and wind — right in your terminal.

## Features

- Auto-detects your current location via IP
- Look up weather for any city by name
- Shows a 3-day forecast by default, or today-only with `now`
- Renders a formatted table with icons, temperature range, rain, and wind

## Installation

```bash
git clone <repo>
cd weather_tool
./setup.sh
```

Requires Python and pip. [pipx](https://pipx.pypa.io/) will be installed automatically if not already present.

## Usage

```bash
weather                  # 3-day forecast for current location
weather now              # today's forecast for current location
weather tokyo            # 3-day forecast for Tokyo
weather tokyo now        # today's forecast for Tokyo
```

## Dependencies

- [`geocoder`](https://pypi.org/project/geocoder/) — IP-based location detection and city name lookup
- [`requests`](https://pypi.org/project/requests/) — HTTP calls to the weather and geocoding APIs
