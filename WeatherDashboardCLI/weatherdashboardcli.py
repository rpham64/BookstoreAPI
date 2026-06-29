import asyncio
import sys

import aiohttp
from pydantic import BaseModel


class Wind(BaseModel):
    speed: float
    deg: int

class WeatherCondition(BaseModel):
    main: str
    description: str

class Main(BaseModel):
    temp: float
    feels_like: float
    humidity: int

class CurrentWeather(BaseModel):
    name: str
    wind: Wind
    weather: list[WeatherCondition]
    main: Main

async def fetch_weather(city: str) -> dict:
    url = f"https://wttr.in/{city}"
    params = { "format": "j1" }

    async with aiohttp.ClientSession() as session:
        async with session.get(url, params = params) as response:
            response.raise_for_status()
            return await response.json(content_type=None)

async def fetch_all(cities: list[str]) -> list:
    results = [fetch_weather(city) for city in cities]
    return await asyncio.gather(*results, return_exceptions=True)

if __name__ == "__main__":
    cities = sys.argv[1:]

    if len(cities) == 0:
        print("No cities provided")
    else:
        results = asyncio.run(fetch_all(cities))

        for result in results:
            area = result["nearest_area"][0]["areaName"][0]["value"]

            current_condition = result["current_condition"][0]
            temp_f = current_condition["temp_F"]
            temp_feels_like_f = current_condition["FeelsLikeF"]
            humidity = current_condition["humidity"]
            wind_speed_kmph = current_condition["windspeedKmph"]
            description = current_condition["weatherDesc"][0]["value"]

            print(f"Location: {area}")
            print(f"Temp: {temp_f} F (feels like {temp_feels_like_f} F)")
            print(f"Humidity: {humidity}%")
            print(f"Wind Speed: {wind_speed_kmph} km/h")
            print(f"Condition: {description}")
            print()