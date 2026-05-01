"""
🌤 Weather Adapter — OpenWeatherMap API (bepul)
API kalit olish: https://openweathermap.org/api
"""
import aiohttp
import asyncio
import os
from adapters.base import BaseAdapter

WEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")


class WeatherAdapter(BaseAdapter):
    name = "Weather"

    async def call(self, task: str) -> str:
        if not WEATHER_API_KEY:
            return "[Weather] OPENWEATHER_API_KEY topilmadi"

        # Shahar nomini topish
        city = self._extract_city(task)
        url = "https://api.openweathermap.org/data/2.5/weather"
        params = {
            "q": city,
            "appid": WEATHER_API_KEY,
            "units": "metric",
            "lang": "ru",
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    if r.status == 404:
                        return f"[Weather] '{city}' shahri topilmadi"
                    data = await r.json()
                    desc = data["weather"][0]["description"].capitalize()
                    temp = data["main"]["temp"]
                    feels = data["main"]["feels_like"]
                    humidity = data["main"]["humidity"]
                    wind = data["wind"]["speed"]
                    city_name = data["name"]

                    return (
                        f"🌤 *{city_name} ob-havosi:*\n"
                        f"• Holat: {desc}\n"
                        f"• Harorat: {temp:.0f}°C (his qilish: {feels:.0f}°C)\n"
                        f"• Namlik: {humidity}%\n"
                        f"• Shamol: {wind} m/s"
                    )
        except asyncio.TimeoutError:
            return "[Weather] Vaqt tugadi"
        except Exception as e:
            return f"[Weather] Xato: {e}"

    def _extract_city(self, task: str) -> str:
        import re
        # "... da ob-havo", "... shahrida havo", "... weather" kabi iboralardan shahar nomini olish
        task = task.strip()
        for kw in ["ob-havo", "havo", "weather", "погода", "temperatura"]:
            task = task.replace(kw, "")
        # Qolgan so'zlar shahar nomi deb hisoblaymiz
        city = re.sub(r"[^\w\s]", "", task).strip()
        return city if city else "Tashkent"
