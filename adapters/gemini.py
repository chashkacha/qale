import aiohttp
import asyncio
from adapters.base import BaseAdapter
from config import GEMINI_API_KEY, REQUEST_TIMEOUT


class GeminiAdapter(BaseAdapter):
    name = "Gemini"

    async def call(self, task: str) -> str:
        if not GEMINI_API_KEY:
            return "[Gemini] API kalit topilmadi"

        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models"
            f"/gemini-1.5-flash:generateContent?key={GEMINI_API_KEY}"
        )
        body = {"contents": [{"parts": [{"text": task}]}]}

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    url,
                    json=body,
                    timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT),
                ) as resp:
                    data = await resp.json()
                    return (
                        data["candidates"][0]["content"]["parts"][0]["text"].strip()
                    )
        except asyncio.TimeoutError:
            return "[Gemini] Vaqt tugadi"
        except Exception as e:
            return f"[Gemini] Xato: {e}"
