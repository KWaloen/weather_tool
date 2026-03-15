from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class EssentialForecast:
    time: datetime
    temperature: float          # celsius
    condition: str              # symbol_code (rain, cloudy, clearsky, etc.)
    precipitation_mm: float     # mm over next hour (0.0 if none)
    wind_speed: float           # m/s
    wind_direction: float       # degrees


@dataclass
class SupplementaryForecast:
    cloud_cover: float          # %
    humidity: float             # %
    pressure: float             # hPa


@dataclass
class ForecastEntry:
    essential: EssentialForecast
    supplementary: SupplementaryForecast


def parse_forecast(data: dict) -> list[ForecastEntry]:
    entries = []

    for item in data["properties"]["timeseries"]:
        instant = item["data"]["instant"]["details"]
        next_1h = item["data"].get("next_1_hours")

        # Skip entries without next_1_hours — they lack per-hour condition/precip
        if not next_1h:
            continue

        essential = EssentialForecast(
            time=datetime.fromisoformat(item["time"].replace("Z", "+00:00")),
            temperature=instant["air_temperature"],
            condition=next_1h["summary"]["symbol_code"],
            precipitation_mm=next_1h["details"].get("precipitation_amount", 0.0),
            wind_speed=instant["wind_speed"],
            wind_direction=instant["wind_from_direction"],
        )

        supplementary = SupplementaryForecast(
            cloud_cover=instant["cloud_area_fraction"],
            humidity=instant["relative_humidity"],
            pressure=instant["air_pressure_at_sea_level"],
        )

        entries.append(ForecastEntry(essential=essential, supplementary=supplementary))

    return entries
