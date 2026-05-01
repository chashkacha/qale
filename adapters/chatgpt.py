import asyncio
import aiohttp
from adapters.base import BaseAdapter
from config import OPENAI_API_KEY, REQUEST_TIMEOUT


class ChatGPTAdapter(BaseAdapter):
    name = "ChatGPT"

    async def call(self, task: str) -> str:
        if not OPENAI_API_KEY:
            return "[ChatGPT] API kalit topilmadi"

        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }
        body = {
            "model": "gpt-4o-mini",
            "messages": [{"role": "user", "content": task}],
            "max_tokens": 600,
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    "https://api.openai.com/v1/chat/completions",
                    headers=headers,
                    json=body,
                    timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT),
                ) as resp:
                    data = await resp.json()
                    return data["choices"][0]["message"]["content"].strip()
        except asyncio.TimeoutError:
            return "[ChatGPT] Vaqt tugadi"
        except Exception as e:
            return f"[ChatGPT] Xato: {e}"
