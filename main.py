"""
main.py — Telegram Orchestrator Bot
Ishga tushurish: python main.py
"""
import asyncio
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

from config import TELEGRAM_TOKEN
from router import TaskRouter
from aggregator import ResponseAggregator
from adapters.chatgpt import ChatGPTAdapter
from adapters.gemini import GeminiAdapter
from adapters.claude_ai import ClaudeAdapter
from adapters.kino_bot import KinoBotAdapter
from adapters.weather import WeatherAdapter
from adapters.wikipedia import WikipediaAdapter
from adapters.news import NewsAdapter
from adapters.currency import CurrencyAdapter
from adapters.youtube import YouTubeAdapter
from adapters.image_gen import ImageGenAdapter

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(message)s",
    level=logging.INFO,
)

# === BARCHA ADAPTERLAR ===
ADAPTERS = {
    "chatgpt":   ChatGPTAdapter(),
    "gemini":    GeminiAdapter(),
    "claude":    ClaudeAdapter(),
    "kino_bot":  KinoBotAdapter(),
    "weather":   WeatherAdapter(),
    "wikipedia": WikipediaAdapter(),
    "news":      NewsAdapter(),
    "currency":  CurrencyAdapter(),
    "youtube":   YouTubeAdapter(),
    "image_gen": ImageGenAdapter(),
}

router      = TaskRouter()
aggregator  = ResponseAggregator()


async def start(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Salom! Men *Orchestrator Botman*.\n\n"
        "Menga istalgan vazifa yuboring — men uni eng mos xizmatlarga yo'naltiraman:\n\n"
        "🤖 ChatGPT · 🧠 Claude · ✨ Gemini\n"
        "🌤 Ob-havo · 📰 Yangiliklar · 💱 Valyuta\n"
        "🎬 Kino · 🎥 YouTube · 📖 Wikipedia · 🎨 Rasm yaratish\n\n"
        "Misol: `Toshkent ob-havosi`, `dollar kursi`, `Elon Musk kim`, `kino komediya`",
        parse_mode="Markdown",
    )


async def help_cmd(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    text = (
        "📋 *Qo'llanma:*\n\n"
        "• `Toshkent ob-havosi` → 🌤 Ob-havo\n"
        "• `dollar kursi` → 💱 Valyuta\n"
        "• `AI yangiliklari` → 📰 Yangiliklar\n"
        "• `Avengers kino` → 🎬 Kino qidirish\n"
        "• `Python tutorial` → 🎥 YouTube\n"
        "• `Albert Einstein kim` → 📖 Wikipedia\n"
        "• `tog' rasmi yarat` → 🎨 DALL-E rasm\n"
        "• `Python dasturi yoz` → 🤖 ChatGPT/Claude\n\n"
        "Istalgan savolni oddiy til bilan yozing!"
    )
    await update.message.reply_text(text, parse_mode="Markdown")


async def handle_task(update: Update, ctx: ContextTypes.DEFAULT_TYPE):
    task = update.message.text
    user = update.effective_user.first_name
    logging.info(f"[{user}] Vazifa: {task}")

    status_msg = await update.message.reply_text("⏳ Tahlil qilinmoqda...")

    selected = router.route(task)
    logging.info(f"Tanlangan: {selected}")

    svc_names = ", ".join(ADAPTERS[s].name for s in selected if s in ADAPTERS)
    await status_msg.edit_text(f"🔄 *{svc_names}* so'rov yuborilmoqda...", parse_mode="Markdown")

    # Parallel chaqiruvlar
    jobs = {svc: ADAPTERS[svc].call(task) for svc in selected if svc in ADAPTERS}
    raw = await asyncio.gather(*jobs.values(), return_exceptions=True)

    results = {}
    for svc, res in zip(jobs.keys(), raw):
        results[ADAPTERS[svc].name] = str(res) if isinstance(res, Exception) else res

    final = aggregator.aggregate(results)

    await status_msg.delete()

    # 4096 belgidan uzun bo'lsa qismlarga bo'lish
    for i in range(0, max(len(final), 1), 4000):
        await update.message.reply_text(final[i:i+4000], parse_mode="Markdown")


def main():
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_task))
    logging.info("✅ Orchestrator Bot ishga tushdi!")
    app.run_polling()


if __name__ == "__main__":
    main()
