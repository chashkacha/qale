# 🤖 Telegram Orchestrator Bot

Bir nechta AI va bot xizmatlarini boshqaradigan master Telegram bot.

## Xizmatlar
| Xizmat | API | Narx |
|--------|-----|------|
| ChatGPT | OpenAI | Pullik |
| Claude | Anthropic | Pullik |
| Gemini | Google | Bepul tier |
| 🌤 Ob-havo | OpenWeatherMap | Bepul |
| 📰 Yangiliklar | NewsAPI | Bepul |
| 💱 Valyuta | ExchangeRate API | Bepul |
| 📖 Wikipedia | Wikipedia | To'liq bepul |
| 🎥 YouTube | YouTube Data v3 | Bepul quota |
| 🎬 Kino | TMDB | Bepul |
| 🎨 Rasm | DALL-E 3 | Pullik |

## Ishga tushurish

```bash
pip install -r requirements.txt
cp .env.example .env
# .env faylga API kalitlarni kiriting
python main.py
```

## Railway Deploy
1. GitHub repoga push qiling
2. railway.app → New Project → GitHub repo tanlang
3. Environment Variables ga .env ichidagi kalitlarni kiriting
4. Deploy!
