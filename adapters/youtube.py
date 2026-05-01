"""
🎥 YouTube Adapter — YouTube Data API v3
API kalit olish: https://console.cloud.google.com → YouTube Data API v3
(Bepul: 10,000 so'rov/kun)
"""
import aiohttp
import asyncio
import os
from adapters.base import BaseAdapter

YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY", "")


class YouTubeAdapter(BaseAdapter):
    name = "YouTube"

    async def call(self, task: str) -> str:
        if not YOUTUBE_API_KEY:
            return "[YouTube] YOUTUBE_API_KEY topilmadi"

        url = "https://www.googleapis.com/youtube/v3/search"
        params = {
            "part": "snippet",
            "q": task,
            "key": YOUTUBE_API_KEY,
            "maxResults": 4,
            "type": "video",
            "relevanceLanguage": "uz",
        }

        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    data = await r.json()
                    items = data.get("items", [])
                    if not items:
                        return "[YouTube] Hech narsa topilmadi"

                    lines = ["🎥 *YouTube natijalar:*\n"]
                    for item in items:
                        vid_id = item["id"]["videoId"]
                        title = item["snippet"]["title"]
                        channel = item["snippet"]["channelTitle"]
                        link = f"https://youtu.be/{vid_id}"
                        lines.append(f"• [{title}]({link})\n  📺 {channel}")

                    return "\n".join(lines)
        except asyncio.TimeoutError:
            return "[YouTube] Vaqt tugadi"
        except Exception as e:
            return f"[YouTube] Xato: {e}"
