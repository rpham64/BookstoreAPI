import asyncio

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

def main():
    print("Hello World!")

if __name__ == "__main__":
    result = asyncio.run(fetch_weather("Pleasanton"))
    print(result)