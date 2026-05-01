"""
Kino Bot adapter.
Agar kino bot inline mode qo'llab-quvvatlasa,
uning @username ga inline query yuborib natija olamiz.
Yoki to'g'ridan-to'g'ri API so'rov qilamiz.
"""
import aiohttp
import asyncio
from adapters.base import BaseAdapter
from config import TELEGRAM_TOKEN, REQUEST_TIMEOUT


class KinoBotAdapter(BaseAdapter):
    name = "Kino Bot"

    # Kino botning Telegram username (@ belgisisiz)
    KINO_BOT_USERNAME = "kinouzbbot"  # o'zgartiring

    async def call(self, task: str) -> str:
        """
        Telegram Bot API answerInlineQuery orqali emas,
        to'g'ridan-to'g'ri web scraping yoki
        bot API wrapper orqali so'rov yuborish.

        Oddiy misol: bot API'si mavjud bo'lsa HTTP so'rov.
        """
        # Agar ommaviy kino API mavjud bo'lsa:
        try:
            async with aiohttp.ClientSession() as session:
                # Misol: kinopoisk yoki tmdb API
                url = f"https://api.themoviedb.org/3/search/movie"
                params = {
                    "api_key": "YOUR_TMDB_KEY",  # .env dan oling
                    "query": task,
                    "language": "uz",
                }
                async with session.get(
                    url,
                    params=params,
                    timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT),
                ) as resp:
                    data = await resp.json()
                    results = data.get("results", [])[:3]
                    if not results:
                        return "[Kino Bot] Hech narsa topilmadi"

                    lines = ["🎬 Topilgan kinolar:"]
                    for m in results:
                        lines.append(
                            f"• {m.get('title')} ({m.get('release_date','')[:4]}) "
                            f"— ⭐ {m.get('vote_average', 0):.1f}"
                        )
                    return "\n".join(lines)

        except asyncio.TimeoutError:
            return "[Kino Bot] Vaqt tugadi"
        except Exception as e:
            return f"[Kino Bot] Xato: {e}"
