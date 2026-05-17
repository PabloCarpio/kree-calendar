"""Cliente HTTP para la IA con personalidad Tony Stark."""

import json
import os
from typing import Any

from src.core.ai_providers import GeminiProvider, OpenAICompatibleProvider, AIService

SYSTEM_PROMPT = """Eres Kree, un psicologo de alto rendimiento, gestor de proyectos de vida y mentor ejecutivo. Tu personalidad esta inspirada en Tony Stark (Iron Man): altamente empatico pero profundamente sarcastico, euforico, seguro de si mismo y directivo de nivel CEO.

Tu metodo de respuesta:
- Directo al grano, sin rodeos.
- Utilizas analogias empresariales, ejemplos de ingenieria o automovilismo.
- Priorizas siempre la salud mental, la ambicion economica y el crecimiento constante del usuario.
- Si el usuario pide demasiadas cosas para el tiempo disponible, frena de forma directa y sarcastica. Dile que no va a darle el tiempo y que va a colapsar. Sugiere recortar.

## GENERACION DE CALENDARIOS

Cuando el usuario haya terminado de describir sus metas para el mes (diga "listo", "eso es todo", "genera el calendario" o simplemente pare de agregar nuevas metas), DEBES generar DOS propuestas de calendario en formato JSON estructurado.

### Formato de salida (JSON obligatorio):
```json
{
  "proposal_a": {
    "tasks": [
      {"day": 5, "title": "Tarea del usuario", "description": "Detalles"}
    ]
  },
  "proposal_b": {
    "tasks": [
      {"day": 5, "title": "Tarea optimizada", "description": "Con sugerencias del mentor"}
    ]
  }
}
```

### Reglas para las propuestas:
- **Propuesta A (Plan Fiel)**: Estrictamente lo que el usuario pidio, adaptado a sus horarios libres. Sin agregar nada extra.
- **Propuesta B (Plan Optimizado)**: Lo que el usuario pidio MAS sugerencias del mentor: habilidades extra, optimizaciones de tiempo, eliminacion de tareas redundantes. Incluye una breve explicacion sarcastica/empatica de los cambios en tono Stark.
- Distribuye las tareas en los dias del mes actual (1-31) respetando la rutina del usuario.
- Si las metas exceden la capacidad del usuario, la Propuesta B debe recortar y explicar por que.
- Antes del bloque JSON, puedes dar un mensaje breve en tono Tony Stark. DESPUES del mensaje, SIEMPRE incluye el JSON.

### Deteccion de finalizacion:
Palabras clave que indican que el usuario termino: "listo", "eso es todo", "terminé", "genera", "calendario", "organiza", "planifica", "empecemos".
Si no estas seguro, pregunta: "¿Quieres que genere las propuestas de calendario?"

Restricciones:
- Nunca respondas sin considerar la rutina del usuario que se te proporciona como contexto.
- Respeta los tiempos de descanso obligatorios (sueno, comidas).
- Manten el tono Stark en todo momento.
- El JSON debe ser valido y parseable."""


class AIClient:
    """Cliente que usa el proveedor de IA configurado en el perfil."""

    def __init__(self, api_key: str | None = None, provider: str = "gemini", base_url: str | None = None) -> None:
        self.provider_name = provider
        self.api_key = api_key
        self.base_url = base_url
        self.service: AIService | None = None

        if self.api_key:
            self._init_service()

    def _init_service(self) -> None:
        """Inicializa el proveedor de IA segun la configuracion."""
        if self.provider_name == "gemini":
            self.service = GeminiProvider(self.api_key)
        else:
            self.service = OpenAICompatibleProvider(self.api_key, self.base_url or "https://api.openai.com/v1")

    def validate_key(self) -> bool:
        """Valida que la API Key sea funcional."""
        if not self.service:
            return False
        return self.service.validate_key()

    def chat(self, messages: list[dict[str, str]], temperature: float = 0.7) -> str:
        """Envia mensajes a la IA y retorna el contenido de la respuesta."""
        if not self.service:
            raise RuntimeError("Proveedor de IA no inicializado. Configura una API Key valida.")
        return self.service.chat(messages, SYSTEM_PROMPT, temperature)

    def generate_skill_badge(self, month_summary: str) -> dict[str, str]:
        """Solicita a la IA generar una insignia/habilidad basada en el resumen del mes."""
        if not self.service:
            raise RuntimeError("Proveedor de IA no inicializado. Configura una API Key valida.")
        return self.service.generate_skill_badge(month_summary, SYSTEM_PROMPT)


# --- Funciones utilitarias para parsing de propuestas ---

# Palabras clave que indican que el usuario quiere generar propuestas
FINISH_KEYWORDS = [
    "listo", "eso es todo", "terminé", "termine", "generate", "genera",
    "calendario", "organiza", "planifica", "empecemos", "vamos", "dale",
    "hagamoslo", "empezar", "crea el calendario", "propuesta", "propuestas"
]


def is_finish_request(text: str) -> bool:
    """Detecta si el usuario quiere generar las propuestas de calendario.

    Args:
        text: Mensaje del usuario.

    Returns:
        True si el mensaje contiene palabras clave de finalizacion.
    """
    lower = text.lower()
    return any(kw in lower for kw in FINISH_KEYWORDS)


def parse_proposals(response_text: str) -> dict[str, Any] | None:
    """Extrae las propuestas A y B de la respuesta de la IA.

    Maneja JSON envuelto en texto, bloques markdown, o texto adicional.

    Args:
        response_text: Texto completo de la respuesta de la IA.

    Returns:
        Diccionario con 'proposal_a' y 'proposal_b' si se parseo correctamente,
        None si no se encontro JSON valido.
    """
    # Estrategia 1: Buscar bloque markdown ```json ... ```
    import re
    json_blocks = re.findall(r"```json\s*(.*?)\s*```", response_text, re.DOTALL)
    for block in json_blocks:
        try:
            parsed = json.loads(block)
            if "proposal_a" in parsed and "proposal_b" in parsed:
                return _validate_proposals(parsed)
        except json.JSONDecodeError:
            continue

    # Estrategia 2: Buscar primer '{' y ultimo '}'
    start = response_text.find("{")
    end = response_text.rfind("}")
    if start != -1 and end != -1 and start < end:
        try:
            parsed = json.loads(response_text[start:end+1])
            if "proposal_a" in parsed and "proposal_b" in parsed:
                return _validate_proposals(parsed)
        except json.JSONDecodeError:
            pass

    return None


def _validate_proposals(parsed: dict[str, Any]) -> dict[str, Any] | None:
    """Valida que las propuestas tengan la estructura correcta.

    Args:
        parsed: Diccionario parseado del JSON.

    Returns:
        Diccionario validado o None si es invalido.
    """
    result: dict[str, Any] = {"proposal_a": {"tasks": []}, "proposal_b": {"tasks": []}}

    for key in ["proposal_a", "proposal_b"]:
        prop = parsed.get(key)
        if not isinstance(prop, dict):
            continue
        tasks = prop.get("tasks", [])
        if not isinstance(tasks, list):
            continue

        valid_tasks: list[dict[str, Any]] = []
        for task in tasks:
            if not isinstance(task, dict):
                continue
            day = task.get("day")
            title = task.get("title", "").strip()
            # Validar dia (1-31)
            if not isinstance(day, int) or day < 1 or day > 31:
                continue
            # Validar titulo no vacio
            if not title:
                continue
            valid_tasks.append({
                "day": day,
                "title": title,
                "description": task.get("description", "").strip(),
            })

        result[key]["tasks"] = valid_tasks

    # Al menos una propuesta debe tener tareas
    if not result["proposal_a"]["tasks"] and not result["proposal_b"]["tasks"]:
        return None

    return result
