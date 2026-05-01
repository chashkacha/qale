"""
📰 News Adapter — NewsAPI.org (bepul: 100 req/kun)
API kalit olish: https://newsapi.org/register
"""
import aiohttp
import asyncio
import os
from adapters.base import BaseAdapter

NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")


class NewsAdapter(BaseAdapter):
    name = "News"

    async def call(self, task: str) -> str:
        if not NEWS_API_KEY:
            return "[News] NEWS_API_KEY topilmadi"

        url = "https://newsapi.org/v2/everything"
        params = {
            "q": task,
            "apiKey": NEWS_API_KEY,
            "pageSize": 4,
            "language": "en",
            "sortBy": "publishedAt",
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    data = await r.json()
                    articles = data.get("articles", [])
                    if not articles:
                        return "[News] Hech qanday yangilik topilmadi"

                    lines = ["📰 *So'nggi yangiliklar:*\n"]
                    for a in articles[:4]:
                        title = a.get("title", "")
                        source = a.get("source", {}).get("name", "")
                        url_a = a.get("url", "")
                        date = a.get("publishedAt", "")[:10]
                        lines.append(f"• [{title}]({url_a})\n  {source} · {date}")

                    return "\n".join(lines)
        except asyncio.TimeoutError:
            return "[News] Vaqt tugadi"
        except Exception as e:
            return f"[News] Xato: {e}"
