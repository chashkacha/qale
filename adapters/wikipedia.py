"""
📖 Wikipedia Adapter — API kalit shart emas, to'liq bepul
"""
import aiohttp
import asyncio
from adapters.base import BaseAdapter


class WikipediaAdapter(BaseAdapter):
    name = "Wikipedia"

    async def call(self, task: str) -> str:
        # Avval O'zbekcha, keyin Ruscha, keyin Inglizcha
        for lang in ["uz", "ru", "en"]:
            result = await self._search(task, lang)
            if result:
                return result
        return "[Wikipedia] Ma'lumot topilmadi"

    async def _search(self, query: str, lang: str) -> str:
        url = f"https://{lang}.wikipedia.org/api/rest_v1/page/summary/{query.replace(' ', '_')}"
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    if r.status != 200:
                        # Search endpoint orqali urinish
                        return await self._search_api(query, lang)
                    data = await r.json()
                    title = data.get("title", "")
                    extract = data.get("extract", "")
                    page_url = data.get("content_urls", {}).get("desktop", {}).get("page", "")
                    if not extract:
                        return ""
                    short = extract[:600] + ("..." if len(extract) > 600 else "")
                    return f"📖 *{title}* (Wikipedia):\n{short}\n🔗 {page_url}"
        except Exception:
            return ""

    async def _search_api(self, query: str, lang: str) -> str:
        url = f"https://{lang}.wikipedia.org/w/api.php"
        params = {
            "action": "query",
            "list": "search",
            "srsearch": query,
            "format": "json",
            "utf8": 1,
            "srlimit": 1,
        }
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    data = await r.json()
                    results = data.get("query", {}).get("search", [])
                    if not results:
                        return ""
                    title = results[0]["title"]
                    snippet = results[0].get("snippet", "").replace("<span class=\"searchmatch\">", "").replace("</span>", "")
                    link = f"https://{lang}.wikipedia.org/wiki/{title.replace(' ', '_')}"
                    return f"📖 *{title}* (Wikipedia):\n{snippet}...\n🔗 {link}"
        except Exception:
            return ""
