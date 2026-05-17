## Why

Actualmente, cuando el usuario describe sus metas en el chat, la IA responde con texto plano en formato JSON. Esto no es usable ni visual. El usuario necesita ver de forma gráfica cómo quedaría su calendario mensual organizado antes de comprometerse con la planificación. La visualización debe mostrar dos opciones comparables (Propuesta A: metas puras vs Propuesta B: metas optimizadas por el mentor) para que el usuario tenga control total sobre su planificación.

## What Changes

- **Prompt engineering avanzado para generación de calendarios**: El System Prompt se extiende para que la IA, al detectar que el usuario ha terminado de describir sus metas, genere dos propuestas de calendario mensual en formato JSON estructurado (Propuesta A y Propuesta B).
- **Nueva vista de previsualización de calendarios**: Interfaz gráfica que muestra lado a lado (split-view) dos calendarios mensuales: Propuesta A (fiel a metas del usuario) y Propuesta B (optimizada con sugerencias del mentor Tony Stark).
- **Acciones de aceptar/cancelar**: Botones "Aceptar Propuesta A", "Aceptar Propuesta B" y "Cancelar/Volver al Chat". Al aceptar, las tareas se insertan automáticamente en la base de datos SQLite para el mes correspondiente.
- **Flujo de cancelación**: Si el usuario cancela, regresa al chat manteniendo el historial de conversación para pedir ajustes.
- **Detección inteligente de finalización**: La IA detecta cuándo el usuario ha terminado de describir sus metas (ya sea explícitamente o implícitamente) y genera las propuestas automáticamente.

## Capabilities

### New Capabilities
- `calendar-preview-generation`: Generación de propuestas de calendario (A y B) a partir del chat, con formato JSON estructurado parseable.
- `calendar-preview-ui`: Vista gráfica de previsualización lado a lado con dos calendarios interactivos y botones de acción.
- `calendar-auto-save`: Persistencia automática de tareas en SQLite al aceptar una propuesta.

### Modified Capabilities
- *(Ninguno - estas son extensiones de flujo, no cambios en requisitos existentes)*

## Impact

- **src/core/ai_client.py**: Se añade lógica de parsing de propuestas JSON del chat.
- **src/gui/views/chat_view.py**: Se integra el flujo de previsualización post-generación.
- **src/gui/main_window.py**: Se añade navegación a la nueva vista de previsualización.
- **src/core/calendar_engine.py**: Se usa el método existente `add_task` para insertar tareas automáticamente.
- **Base de datos SQLite**: Tabla `tasks` recibe inserciones masivas desde la vista de previsualización.
