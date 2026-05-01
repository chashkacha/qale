"""
💱 Currency Adapter — exchangerate-api.com (bepul, ro'yxatdan o'tish shart emas)
"""
import aiohttp
import asyncio
import re
from adapters.base import BaseAdapter


class CurrencyAdapter(BaseAdapter):
    name = "Currency"

    # Asosiy valyutalar
    CURRENCY_NAMES = {
        "dollar": "USD", "usd": "USD", "$": "USD",
        "euro": "EUR", "eur": "EUR", "€": "EUR",
        "rubl": "RUB", "rub": "RUB", "рубль": "RUB",
        "som": "UZS", "uzs": "UZS", "so'm": "UZS",
        "yuan": "CNY", "cny": "CNY",
        "pound": "GBP", "gbp": "GBP",
        "lira": "TRY", "try": "TRY",
        "tenge": "KZT", "kzt": "KZT",
    }

    async def call(self, task: str) -> str:
        task_lower = task.lower()

        # Valyutalarni aniqlash
        found = []
        for name, code in self.CURRENCY_NAMES.items():
            if name in task_lower and code not in found:
                found.append(code)

        base = found[0] if found else "USD"
        targets = found[1:] if len(found) > 1 else ["UZS", "RUB", "EUR"]

        try:
            async with aiohttp.ClientSession() as session:
                url = f"https://open.er-api.com/v6/latest/{base}"
                async with session.get(url, timeout=aiohttp.ClientTimeout(total=15)) as r:
                    data = await r.json()
                    if data.get("result") != "success":
                        return f"[Currency] Kurs topilmadi: {base}"

                    rates = data["rates"]
                    lines = [f"💱 *{base} valyuta kurslari:*\n"]
                    for t in targets:
                        if t in rates:
                            val = rates[t]
                            lines.append(f"• 1 {base} = {val:,.2f} {t}")

                    # Qo'shimcha mashhur kurslar
                    extras = ["USD", "EUR", "RUB", "UZS"]
                    for t in extras:
                        if t != base and t not in targets and t in rates:
                            lines.append(f"• 1 {base} = {rates[t]:,.2f} {t}")

                    return "\n".join(lines)
        except asyncio.TimeoutError:
            return "[Currency] Vaqt tugadi"
        except Exception as e:
            return f"[Currency] Xato: {e}"
