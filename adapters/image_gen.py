"""
🎨 Image Generation Adapter — OpenAI DALL-E 3
(OpenAI API kalit kerak)
"""
import aiohttp
import asyncio
import os
from adapters.base import BaseAdapter

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")


class ImageGenAdapter(BaseAdapter):
    name = "ImageGen"

    async def call(self, task: str) -> str:
        if not OPENAI_API_KEY:
            return "[ImageGen] OPENAI_API_KEY topilmadi"

        headers = {
            "Authorization": f"Bearer {OPENAI_API_KEY}",
            "Content-Type": "application/json",
        }
        body = {
            "model": "dall-e-3",
            "prompt": task,
            "n": 1,
            "size": "1024x1024",
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    "https://api.openai.com/v1/images/generations",
                    headers=headers,
                    json=body,
                    timeout=aiohttp.ClientTimeout(total=45),
                ) as r:
                    data = await r.json()
                    if "error" in data:
                        return f"[ImageGen] {data['error']['message']}"
                    image_url = data["data"][0]["url"]
                    return f"🎨 *Rasm yaratildi:*\n{image_url}"
        except asyncio.TimeoutError:
            return "[ImageGen] Vaqt tugadi (rasm yaratish uzoq)"
        except Exception as e:
            return f"[ImageGen] Xato: {e}"
