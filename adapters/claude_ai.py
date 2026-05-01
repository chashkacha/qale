import aiohttp
import asyncio
from adapters.base import BaseAdapter
from config import ANTHROPIC_API_KEY, REQUEST_TIMEOUT


class ClaudeAdapter(BaseAdapter):
    name = "Claude"

    async def call(self, task: str) -> str:
        if not ANTHROPIC_API_KEY:
            return "[Claude] API kalit topilmadi"

        headers = {
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "Content-Type": "application/json",
        }
        body = {
            "model": "claude-haiku-4-5-20251001",
            "max_tokens": 600,
            "messages": [{"role": "user", "content": task}],
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    "https://api.anthropic.com/v1/messages",
                    headers=headers,
                    json=body,
                    timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT),
                ) as resp:
                    data = await resp.json()
                    return data["content"][0]["text"].strip()
        except asyncio.TimeoutError:
            return "[Claude] Vaqt tugadi"
        except Exception as e:
            return f"[Claude] Xato: {e}"
