"""
Router — foydalanuvchi vazifasini tahlil qilib,
qaysi xizmatlarga yuborishni belgilaydi.
"""
from config import SERVICE_ROUTES, MAX_PARALLEL_SERVICES


class TaskRouter:
    def route(self, task: str) -> list[str]:
        """
        Vazifaga qarab xizmatlar ro'yxatini qaytaradi.
        Misol: "kino yoz" → ["kino_bot", "chatgpt"]
        """
        task_lower = task.lower()
        scores: dict[str, int] = {}

        for service, cfg in SERVICE_ROUTES.items():
            for kw in cfg["keywords"]:
                if kw in task_lower:
                    scores[service] = scores.get(service, 0) + 1

        # Ball bo'yicha tartiblash
        ranked = sorted(scores.items(), key=lambda x: -x[1])
        selected = [svc for svc, _ in ranked[:MAX_PARALLEL_SERVICES]]

        # Hech kim tanlanmasa — ChatGPT va Claude default
        if not selected:
            selected = ["chatgpt", "claude"]

        return selected
