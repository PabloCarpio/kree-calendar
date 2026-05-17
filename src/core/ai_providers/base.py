"""Clase base abstracta para proveedores de IA."""

from abc import ABC, abstractmethod
from typing import Any


class AIService(ABC):
    """Interfaz abstracta para cualquier proveedor de IA."""

    @abstractmethod
    def validate_key(self) -> bool:
        """Valida que la configuracion/API key sea funcional."""
        ...

    @abstractmethod
    def chat(self, messages: list[dict[str, str]], system_prompt: str, temperature: float = 0.7) -> str:
        """Envia mensajes y retorna la respuesta de la IA."""
        ...

    @abstractmethod
    def generate_skill_badge(self, month_summary: str, system_prompt: str) -> dict[str, str]:
        """Genera una insignia/habilidad basada en el resumen del mes."""
        ...
