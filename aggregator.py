"""
Aggregator — barcha xizmatlardan kelgan javoblarni
formatlashtirib, bitta chiroyli javob qiladi.
"""


class ResponseAggregator:
    def aggregate(self, results: dict[str, str]) -> str:
        """
        results = {"ChatGPT": "...", "Claude": "...", "Kino Bot": "..."}
        → birlashtirilgan Telegram xabari
        """
        if not results:
            return "❌ Hech qanday xizmatdan javob kelmadi."

        lines = ["📊 *Barcha xizmatlardan javoblar:*\n"]

        icons = {
            "ChatGPT": "🤖",
            "Gemini": "✨",
            "Claude": "🧠",
            "Kino Bot": "🎬",
        }

        for service, response in results.items():
            icon = icons.get(service, "🔹")
            # Xato javoblarni qisqacha ko'rsatish
            if response.startswith(f"[{service}]"):
                lines.append(f"{icon} *{service}:* `{response}`\n")
            else:
                # Uzun javobni qisqartirish
                short = response[:400] + ("..." if len(response) > 400 else "")
                lines.append(f"{icon} *{service}:*\n{short}\n")

        # Agar bitta xizmat bo'lsa, sarlavhasiz qaytarish
        if len(results) == 1:
            only = next(iter(results.values()))
            return only

        return "\n".join(lines)

    def aggregate_smart(self, results: dict[str, str], task: str) -> str:
        """
        Kelajakda: Claude yoki ChatGPT barcha javoblarni o'qib,
        eng yaxshi bitta xulosa chiqaradi.
        """
        combined = self.aggregate(results)
        # Bu yerga "meta-aggregation" AI chaqiruvi qo'shish mumkin:
        # final = chatgpt.call(f"Quyidagi javoblar asosida xulosa chiqar:\n{combined}")
        return combined
