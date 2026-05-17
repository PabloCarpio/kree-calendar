"""Proveedor de IA usando Google Gemini (gratis via Google AI Studio)."""

import json
import re
import time
from typing import Any

from google import genai
from google.genai import types

from .base import AIService


class GeminiProvider(AIService):
    """Cliente para Google Gemini API usando la libreria oficial google-genai.

    Incluye rate limiting y retry automatico para manejar errores 429
    (RESOURCE_EXHAUSTED) comunes en el tier gratuito.
    """

    # Rate limit del tier gratuito: maximo 1 request cada 2 segundos
    MIN_REQUEST_INTERVAL = 2.0
    MAX_RETRIES = 3

    def __init__(self, api_key: str) -> None:
        self.api_key = api_key
        self.client = genai.Client(api_key=api_key)
        self._last_request_time: float = 0.0

    def _rate_limit(self) -> None:
        """Espera el tiempo necesario para respetar el rate limit."""
        now = time.time()
        elapsed = now - self._last_request_time
        if elapsed < self.MIN_REQUEST_INTERVAL:
            sleep_time = self.MIN_REQUEST_INTERVAL - elapsed
            time.sleep(sleep_time)
        self._last_request_time = time.time()

    @staticmethod
    def _extract_retry_delay(error_msg: str) -> int:
        """Extrae el tiempo de espera recomendado del mensaje de error."""
        # Busca patrones como 'Please retry in 50s' o 'retryDelay': '50s'
        match = re.search(r"retry[\s_]*(?:in|delay)['\"\s:]+(\d+)s", error_msg, re.IGNORECASE)
        if match:
            return int(match.group(1))
        match = re.search(r"retry[\s_]*(?:in|delay)['\"\s:]+(\d+)", error_msg, re.IGNORECASE)
        if match:
            return int(match.group(1))
        return 60  # Default: esperar 60 segundos

    def _generate_with_retry(self, contents: list, system_prompt: str, temperature: float) -> str:
        """Envia una peticion a Gemini con rate limiting y retry."""
        last_error = None

        for attempt in range(1, self.MAX_RETRIES + 1):
            self._rate_limit()
            try:
                response = self.client.models.generate_content(
                    model="gemini-2.0-flash",
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=system_prompt,
                        temperature=temperature,
                    ),
                )
                return response.text
            except Exception as exc:
                error_str = str(exc)
                last_error = exc

                if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
                    retry_delay = self._extract_retry_delay(error_str)
                    if attempt < self.MAX_RETRIES:
                        time.sleep(retry_delay)
                        continue

                # Si no es un error 429 o ya se agotaron los reintentos, relanzar
                raise

        raise last_error or RuntimeError("Maximos reintentos agotados al contactar Gemini.")

    def validate_key(self) -> bool:
        """Valida la API key intentando listar modelos disponibles."""
        try:
            self._rate_limit()
            models = list(self.client.models.list())
            return len(models) > 0
        except Exception:
            return False

    def chat(self, messages: list[dict[str, str]], system_prompt: str, temperature: float = 0.7) -> str:
        """Envia mensajes a Gemini y retorna la respuesta.

        Args:
            messages: Lista de mensajes con claves 'role' y 'content'.
            system_prompt: El system prompt con la personalidad Tony Stark.
            temperature: Temperatura de generacion (0.0 - 1.0).
        """
        # Construir el contenido completo: historial + mensaje actual
        contents = []
        user_message = ""

        for msg in messages:
            role = msg["role"]
            text = msg["content"]
            if role == "user":
                user_message = text
                contents.append(types.Content(role="user", parts=[types.Part(text=text)]))
            elif role == "assistant":
                contents.append(types.Content(role="model", parts=[types.Part(text=text)]))
            elif role == "system":
                # Para mensajes de sistema (contexto del usuario), los agregamos como texto del usuario
                if user_message:
                    user_message = f"{text}\n\n{user_message}"
                else:
                    user_message = text

        # Si no hay historial previo, enviamos solo el mensaje del usuario
        if not contents and user_message:
            contents = [types.Content(role="user", parts=[types.Part(text=user_message)])]

        return self._generate_with_retry(contents, system_prompt, temperature)

    def generate_skill_badge(self, month_summary: str, system_prompt: str) -> dict[str, str]:
        """Genera una insignia/habilidad basada en el resumen del mes."""
        prompt = (
            f"Basado en el siguiente resumen de tareas completadas este mes, genera UNA habilidad/insignia "
            f"creativa tipo RPG de negocios. Responde UNICAMENTE en JSON con las claves 'name' y 'description'.\n\n"
            f"Resumen del mes:\n{month_summary}"
        )

        contents = [types.Content(role="user", parts=[types.Part(text=prompt)])]
        content = self._generate_with_retry(contents, system_prompt, 0.9)

        # Intentar parsear JSON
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
