import unicodedata
from itertools import groupby
from parse import ForecastEntry

CONDITION_ICONS = {
    "clearsky": "☀️",
    "fair": "⛅",
    "partlycloudy": "⛅",
    "cloudy": "☁️",
    "heavyrain": "🌧️",
    "lightrain": "🌦️",
    "rain": "🌧️",
    "snow": "❄️",
    "sleet": "🌨️",
    "fog": "🌫️",
    "thunder": "🌩️",
}

# Visual width of content between │ borders
INNER = 66

# Longest tokens first so greedy prefix matching works correctly
_COND_TOKENS = sorted([
    "rainshowers", "snowshowers", "sleetshowers", "clearsky",
    "thunder", "showers", "twilight", "partly", "cloudy", "clear",
    "heavy", "light", "sleet", "rain", "snow", "fair", "polar",
    "sky", "fog", "and", "day", "night",
], key=len, reverse=True)

_SKIP_TOKENS = {"day", "night", "polartwilight"}


def _icon(condition: str) -> str:
    return next((v for k, v in CONDITION_ICONS.items() if k in condition), "  ")


def _fmt_condition(s: str) -> str:
    words = []
    for part in s.split("_"):
        remaining = part
        while remaining:
            for token in _COND_TOKENS:
                if remaining.startswith(token):
                    words.append(token)
                    remaining = remaining[len(token):]
                    break
            else:
                words.append(remaining)
                break
    return " ".join(w.capitalize() for w in words if w not in _SKIP_TOKENS)


def _char_width(ch: str) -> int:
    cp = ord(ch)
    if cp in (0xFE0F, 0xFE0E):       # variation selectors are zero-width
        return 0
    if unicodedata.east_asian_width(ch) in ("W", "F"):
        return 2
    if 0x1F000 <= cp <= 0x1FFFF:     # modern emoji block
        return 2
    if 0x2600 <= cp <= 0x27BF:       # misc symbols / dingbats (☀⛅☁❄…)
        return 2
    return 1


def _vlen(s: str) -> int:
    return sum(_char_width(ch) for ch in s)


def _ljust(s: str, width: int) -> str:
    return s + " " * max(0, width - _vlen(s))


def _rjust(s: str, width: int) -> str:
    return " " * max(0, width - _vlen(s)) + s


def _center(s: str, width: int) -> str:
    pad = max(0, width - _vlen(s))
    return " " * (pad // 2) + s + " " * (pad - pad // 2)


def _box(content: str) -> str:
    """Wrap content in │ borders, padding visually to INNER width."""
    return f"  │{_ljust(content, INNER)}│"


def render_entries(entries: list[ForecastEntry], city: str, country: str) -> None:
    by_day = groupby(entries, key=lambda e: e.essential.time.date())

    print()
    print(f"  ╔{'═' * INNER}╗")
    print(_box(_center("🌍  Weather Forecast", INNER)))
    print(_box(_center(f"{city}, {country}", INNER)))
    print(f"  ╚{'═' * INNER}╝")
    print()

    # Column visual widths (must sum to INNER when combined with spacing):
    # 2 + 5 + 2 + 19 + 2 + 8 + 2 + 10 + 2 + 12 + 2 = 66
    C_HOUR = 5
    C_COND = 19
    C_TEMP = 8
    C_RAIN = 10
    C_WIND = 12

    for date, day_entries in by_day:
        day_label = date.strftime("%A, %d %B %Y")
        day_list = list(day_entries)

        temps = [e.essential.temperature for e in day_list]

        print(f"  ┌{'─' * INNER}┐")
        print(_box(f"  {day_label}"))
        print(_box(f"   Low: {min(temps):.1f}°C    High: {max(temps):.1f}°C"))
        print(f"  ├{'─' * INNER}┤")

        hdr = (f"  {'Hour':<{C_HOUR}}  "
               f"{'Condition':>{C_COND}}  {'Temp':>{C_TEMP}}  "
               f"{'Rain':>{C_RAIN}}  {'Wind':>{C_WIND}}  ")
        sep = (f"  {'─'*C_HOUR}  "
               f"{'─'*C_COND}  {'─'*C_TEMP}  "
               f"{'─'*C_RAIN}  {'─'*C_WIND}  ")
        print(_box(hdr))
        print(_box(sep))

        for e in day_list:
            ess = e.essential
            hour = ess.time.strftime("%H:%M")
            icon = _icon(ess.condition)
            text = _fmt_condition(ess.condition)[:C_COND - _vlen(icon) - 1]
            cond = _rjust(f"{icon} {text}", C_COND)
            temp = f"{ess.temperature:>{C_TEMP}.1f}°C"[: C_TEMP]
            rain = f"{ess.precipitation_mm:.1f}mm".rjust(C_RAIN)
            wind = f"{ess.wind_speed:.1f}m/s {ess.wind_direction:.0f}°".rjust(C_WIND)

            row = f"  {hour:<{C_HOUR}}  {cond}  {temp}  {rain}  {wind}  "
            print(_box(row))

        print(f"  └{'─' * INNER}┘")
        print()
