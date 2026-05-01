import os

# === TELEGRAM ===
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "YOUR_BOT_TOKEN")

# === AI SERVICES ===
OPENAI_API_KEY    = os.getenv("OPENAI_API_KEY", "")
GEMINI_API_KEY    = os.getenv("GEMINI_API_KEY", "")
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")

# === OTHER APIs ===
OPENWEATHER_API_KEY = os.getenv("OPENWEATHER_API_KEY", "")
NEWS_API_KEY        = os.getenv("NEWS_API_KEY", "")
YOUTUBE_API_KEY     = os.getenv("YOUTUBE_API_KEY", "")
TMDB_API_KEY        = os.getenv("TMDB_API_KEY", "")

# === ROUTER — har bir xizmat qaysi so'zlarda ishlatilsin ===
SERVICE_ROUTES = {
    "chatgpt": {
        "keywords": ["yoz", "tushuntir", "kod", "dastur", "essay", "matn", "yordam",
                     "qanday", "nima", "nima uchun", "how", "write", "explain", "code"],
    },
    "claude": {
        "keywords": ["mantiq", "fikr", "muhokama", "tahlil", "tarix", "fan",
                     "logic", "analyze", "history", "science", "matematik"],
    },
    "gemini": {
        "keywords": ["rasm", "tasvir", "photo", "image", "jadval", "hisob"],
    },
    "wikipedia": {
        "keywords": ["kim", "nima", "qachon", "qayerda", "wikipedia", "malumot",
                     "tarixi", "biografiya", "who is", "what is", "when was"],
    },
    "weather": {
        "keywords": ["ob-havo", "havo", "weather", "harorat", "temperatura",
                     "yomgir", "qor", "shamol", "bugun havo"],
    },
    "news": {
        "keywords": ["yangilik", "xabar", "news", "songgi", "oxirgi",
                     "bugun nima", "voqea", "hodisa"],
    },
    "currency": {
        "keywords": ["kurs", "valyuta", "dollar", "euro", "rubl", "som",
                     "currency", "exchange", "usd", "eur", "rub", "uzs"],
    },
    "youtube": {
        "keywords": ["youtube", "video", "korish", "dars", "tutorial",
                     "qoshiq", "music", "film youtube"],
    },
    "kino_bot": {
        "keywords": ["kino", "film", "serial", "skachat", "tomosha",
                     "movie", "series", "watch"],
    },
    "image_gen": {
        "keywords": ["rasm yarat", "surat yarat", "draw", "generate image",
                     "chiz", "create image", "dall-e"],
    },
}

MAX_PARALLEL_SERVICES = 3
REQUEST_TIMEOUT = 20
