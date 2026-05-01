"""
adapters/base.py — barcha adapterlar uchun asosiy sinf
"""
from abc import ABC, abstractmethod


class BaseAdapter(ABC):
    name: str = "unknown"

    @abstractmethod
    async def call(self, task: str) -> str:
        """Xizmatni chaqiradi va string javob qaytaradi"""
        pass
