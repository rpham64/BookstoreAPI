# 🧩 Problem: Weather Dashboard CLI

Build a CLI that fetches real weather data from a free API and displays a formatted summary. This problem introduces project environment setup, async networking, and data modeling with Pydantic.

---

## Setup

New concepts: `venv`, `pip`

```bash
python -m venv .venv
source .venv/bin/activate        # Mac/Linux
# .venv\Scripts\activate         # Windows

pip install aiohttp pydantic
```

---

## Requirements

### 1. Pydantic models

Use `BaseModel` (not `@dataclass`) to model the API response.

- `Wind` — `speed: float`, `deg: int`
- `WeatherCondition` — `main: str`, `description: str`
- `CurrentWeather` — `name: str` (city), `wind: Wind`, `weather: list[WeatherCondition]`, and a nested `main` object with `temp`, `feels_like`, `humidity`

### 2. `async` fetch function

Write an `async` function `fetch_weather(city: str)` that calls this free endpoint (no API key needed):

```
https://wttr.in/{city}?format=j1
```

> 💡 Use `aiohttp.ClientSession` as a context manager (`async with`)

### 3. List comprehensions

Use list comprehensions to extract:

- All condition descriptions from the `weather` list
- Cities from a batch that returned valid data

### 4. Concurrent fetch

Write a `fetch_all(cities: list[str])` async function that fetches multiple cities **concurrently** using `asyncio.gather()`.

### 5. Display

Print a summary per city in this format:

```
📍 London
   🌡  18.4°C  (feels like 16.1°C)
   💧 Humidity: 72%
   💨 Wind: 14.2 km/h
   ☁️  Conditions: light rain, overcast clouds
```

---

## Expected Usage

```bash
python weather.py London Tokyo "San Francisco"
```

All three cities are fetched concurrently, results printed in order.

---

## Concepts Practiced

| Concept | Where used |
| --- | --- |
| `venv` + `pip` | Project setup |
| `pydantic BaseModel` | Modeling API response |
| `async def` + `await` | Fetching data |
| `asyncio.gather()` | Concurrent requests |
| `aiohttp` context manager | HTTP session |
| List comprehensions | Extracting conditions, filtering cities |
| `sys.argv` | Accepting CLI arguments |
| f-strings | Formatting output |

---

## Hint

`wttr.in` returns a different JSON structure than OpenWeatherMap. Read the raw response first before writing your Pydantic models.