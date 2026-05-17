"""Proveedor de IA compatible con API tipo OpenAI (OpenAI, OpenRouter, Groq, etc.)."""

import json
from typing import Any

import requests

from .base import AIService


class OpenAICompatibleProvider(AIService):
    """Cliente para APIs compatibles con OpenAI (OpenAI, OpenRouter, Groq, etc.)."""

    # Modelo por defecto para OpenRouter (Gemini Flash)
    DEFAULT_MODEL = "google/gemini-2.0-flash-001"

    def __init__(self, api_key: str, base_url: str = "https://api.openai.com/v1") -> None:
        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.is_openrouter = "openrouter" in self.base_url.lower()
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        })
        # OpenRouter recomienda estos headers adicionales
        if self.is_openrouter:
            self.session.headers.update({
                "HTTP-Referer": "https://kree-calendar.local",
                "X-Title": "Kree Calendar",
            })

    def validate_key(self) -> bool:
        """Valida la API key haciendo una peticion ligera."""
        try:
            resp = self.session.get(f"{self.base_url}/models", timeout=10)
            return resp.status_code == 200
        except requests.RequestException:
            return False

    def chat(self, messages: list[dict[str, str]], system_prompt: str, temperature: float = 0.7) -> str:
        """Envia mensajes a la API y retorna la respuesta."""
        payload = {
            "model": self.DEFAULT_MODEL if self.is_openrouter else "gpt-4o-mini",
            "messages": [{"role": "system", "content": system_prompt}] + messages,
            "temperature": temperature,
        }
        try:
            resp = self.session.post(f"{self.base_url}/chat/completions", json=payload, timeout=60)
            resp.raise_for_status()
            data = resp.json()
            return data["choices"][0]["message"]["content"]
        except requests.HTTPError as exc:
            raise RuntimeError(f"Error de API: {exc.response.status_code} - {exc.response.text}") from exc
        except requests.RequestException as exc:
            raise RuntimeError(f"Error de red: {exc}") from exc

    def generate_skill_badge(self, month_summary: str, system_prompt: str) -> dict[str, str]:
        """Genera una insignia/habilidad basada en el resumen del mes."""
        prompt = (
            f"Basado en el siguiente resumen de tareas completadas este mes, genera UNA habilidad/insignia "
            f"creativa tipo RPG de negocios. Responde UNICAMENTE en JSON con las claves 'name' y 'description'.\n\n"
            f"Resumen del mes:\n{month_summary}"
        )

        content = self.chat([{"role": "user", "content": prompt}], system_prompt=system_prompt, temperature=0.9)

        try:
            parsed = json.loads(content)
            return {"name": parsed.get("name", "Habilidad Desconocida"), "description": parsed.get("description", "")}
        except json.JSONDecodeError:
            start = content.find("{")
            end = content.rfind("}")
            if start != -1 and end != -1:
                try:
                    parsed = json.loads(content[start:end+1])
                    return {"name": parsed.get("name", "Habilidad Desconocida"), "description": parsed.get("description", "")}
                except json.JSONDecodeError:
                    pass
            return {"name": "Habilidad Desconocida", "description": content[:200]}
