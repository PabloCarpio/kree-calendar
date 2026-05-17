## Context

El chat actual responde con texto plano. El usuario necesita una experiencia visual para aprobar o rechazar la planificación antes de que se guarde. Este diseño se centra en el flujo post-chat: generar → previsualizar → aceptar/cancelar.

## Goals / Non-Goals

**Goals:**
- La IA debe generar dos propuestas (A y B) en formato JSON estructurado tras la negociación.
- Mostrar una previsualización gráfica lado a lado de ambas propuestas.
- Permitir al usuario aceptar una propuesta (A o B) y que las tareas se guarden automáticamente en el mes actual.
- Permitir al usuario cancelar y volver al chat sin guardar nada.
- Detectar automáticamente cuándo el usuario ha terminado de describir sus metas.

**Non-Goals:**
- No se permite editar tareas individualmente desde la previsualización (solo aceptar/rechazar).
- No se soporta previsualización de meses futuros/pasados a menos que el usuario lo especifique explícitamente en el chat.
- No se implementa drag-and-drop en la previsualización (solo lectura).

## Decisions

- **Formato de salida de la IA: JSON estricto**
  - *Rationale*: Para parsear fácilmente las propuestas sin usar regex complejos. El System Prompt instruirá a la IA a devolver SIEMPRE un bloque JSON con las claves `proposal_a` y `proposal_b`.
  - *Estructura JSON*:
    ```json
    {
      "proposal_a": {
        "tasks": [{"day": 5, "title": "...", "description": "..."}]
      },
      "proposal_b": {
        "tasks": [{"day": 5, "title": "...", "description": "..."}]
      }
    }
    ```
  - *Alternativa considerada*: Formato markdown con tablas — descartado por fragilidad en el parsing.

- **Vista de previsualización: Split-screen horizontal**
  - *Rationale*: El usuario puede comparar fácilmente las dos propuestas. Cada lado muestra un `CalendarGrid` simplificado (solo lectura) con las tareas asignadas.
  - *Alternativa considerada*: Tabs (pestañas) — descartado porque no permite comparación simultánea.

- **Persistencia al aceptar: Inserción masiva vía CalendarEngine**
  - *Rationale*: Reutilizar el método existente `add_task` en bucle. No requiere cambios en la base de datos.
  - *Alternativa considerada*: Transacción SQL personalizada — innecesaria ya que `add_task` ya maneja la conexión.

- **Detección de finalización: Prompt engineering**
  - *Rationale*: En lugar de un botón "Generar calendario", la IA detecta cuando el usuario ha dado suficiente contexto. Esto mantiene la experiencia conversacional.
  - *Trigger*: El usuario dice frases como "eso es todo", "listo", "genera el calendario" o simplemente deja de añadir metas nuevas (la IA pregunta "¿Quieres que genere las propuestas?").

## Risks / Trade-offs

- **[Riesgo] IA no genera JSON válido** → *[Mitigación]* Prompt muy estricto + fallback de parsing con regex para extraer bloques JSON. Si falla todo, mostrar error y pedir al usuario que reformule.
- **[Riesgo] Tareas asignadas a días inválidos** → *[Mitigación]* Validación en el parser: descartar tareas con `day < 1` o `day > 31` (o según el mes actual).
- **[Trade-off] Solo mes actual por defecto** → El usuario debe especificar explícitamente si quiere otro mes. Esto simplifica el flujo pero puede ser restrictivo para planificación futura.

## Migration Plan

- No aplica (feature nuevo). El flujo de chat existente se extiende, no se rompe.

## Open Questions

- ¿Se debe permitir al usuario pedir cambios específicos a una propuesta desde la previsualización (ej. "mueve esta tarea al día 10") o solo volver al chat?
- ¿El botón "Aceptar" debe generar automáticamente las metas semanales o solo las tareas diarias?
