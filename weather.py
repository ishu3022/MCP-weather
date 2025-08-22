from mcp.server.fastmcp import FastMCP
import os
import requests
from dotenv import load_dotenv
import asyncio

# Load API key from .env
load_dotenv()
ACCU_API_KEY = os.getenv("ACCUWEATHER_API_KEY")

mcp = FastMCP("Weather")

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get the weather for a given location using AccuWeather API"""
    try:
        # Step 1: Get location key from AccuWeather
        location_url = f"http://dataservice.accuweather.com/locations/v1/cities/search?apikey={ACCU_API_KEY}&q={location}"
        loc_res = requests.get(location_url)
        loc_res.raise_for_status()
        loc_data = loc_res.json()
        if not loc_data:
            return f"❌ Could not find location: {location}"

        location_key = loc_data[0]["Key"]

        # Step 2: Get current conditions
        weather_url = f"http://dataservice.accuweather.com/currentconditions/v1/{location_key}?apikey={ACCU_API_KEY}"
        weather_res = requests.get(weather_url)
        weather_res.raise_for_status()
        weather_data = weather_res.json()

        if not weather_data:
            return f"❌ No weather data found for {location}"

        text = weather_data[0]["WeatherText"]
        temp = weather_data[0]["Temperature"]["Metric"]["Value"]

        return f"🌤️ Weather in {location}: {text}, {temp}°C"

    except Exception as e:
        return f"⚠️ Error fetching weather: {e}"

if __name__ == "__main__":
    asyncio.run(mcp.run(transport="stdio"))





