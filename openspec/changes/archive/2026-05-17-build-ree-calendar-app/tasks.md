## 1. Project Setup and Infrastructure

- [x] 1.1 Create project directory structure (`data/`, `src/core/`, `src/gui/components/`, `src/gui/views/`, `exports/`)
- [x] 1.2 Create `requirements.txt` with dependencies: `customtkinter`, `requests`, `icalendar`, `matplotlib`, `Pillow`
- [x] 1.3 Create `.cursorrules` with instrucciones de desarrollo para el editor de IA
- [x] 1.4 Initialize `data/profile.json` with schema base vacío
- [x] 1.5 Initialize SQLite database (`data/kree_calendar.db`) con tablas: `calendars`, `tasks`, `chat_history`

## 2. Core Engine Modules

- [x] 2.1 Implement `src/core/ai_client.py` — cliente HTTP para OpenCode Go API con gestión de API Key, System Prompt Tony Stark, historial de conversación y manejo de errores
- [x] 2.2 Implement `src/core/ics_generator.py` — generador de archivos .ics usando `icalendar`, compatible con Google Calendar, con timezone local
- [x] 2.3 Implement `src/core/profile_manager.py` — CRUD de perfil de usuario en JSON (`data/profile.json`) con validaciones
- [x] 2.4 Implement `src/core/calendar_engine.py` — lógica de persistencia de calendarios y tareas en SQLite

## 3. GUI Framework and Main Window

- [x] 3.1 Implement `src/gui/main_window.py` — ventana principal oscura con layout de sidebar + área central, manejo de vistas y tema dark
- [x] 3.2 Implement `src/gui/components/sidebar_menu.py` — sidebar izquierdo con lista de 12 meses, botón "Seguir Planificando" y navegación
- [x] 3.3 Implement `src/gui/components/chat_box.py` — componente de chat con scroll, burbujas de mensaje (usuario vs IA) y input de texto
- [x] 3.4 Implement `src/gui/components/calendar_grid.py` — grid mensual con celdas de días, lista de tareas por día, metas semanales y panel de resumen mensual
- [x] 3.5 Implement `src/gui/components/radar_chart.py` — gráfico de radar estático de 8 ejes usando `matplotlib` embebido en CustomTkinter
- [x] 3.6 Implement `src/gui/components/task_item.py` — widget reutilizable para representar una tarea con opciones de editar y mover

## 4. Onboarding and Profile

- [x] 4.1 Implement `src/gui/views/onboarding_view.py` — pantalla de primer inicio con formulario de API Key y validación contra la API
- [x] 4.2 Implement `src/gui/views/routine_interview_view.py` — formulario estructurado de entrevista de rutina (Estudios, Trabajo, Metas, Descanso)
- [x] 4.3 Implement `src/gui/views/profile_view.py` — vista de perfil estilo ficha RPG con datos de usuario, lista de habilidades y radar chart
- [x] 4.4 Conectar onboarding con persistencia: guardar API Key y perfil en `data/profile.json`
- [x] 5.1 Implement `src/gui/views/chat_view.py` — vista central de chat con logo de lobo Pixel Art en la parte superior e integración con `ai_client.py`
- [x] 5.2 Implement lógica de envío de perfil como contexto en cada mensaje de planificación
- [x] 5.3 Implement generación de Propuesta A (fiel) y Propuesta B (optimizada) tras finalizar negociación
- [x] 5.4 Implement historial de chat por mes en SQLite con carga y guardado automático
- [x] 5.5 Implement detección de sobrecarga por IA y mensajes de freno sarcástico
- [x] 5.6 Implement limpieza de historial de chat tras exportación exitosa
- [x] 6.1 Implement renderizado de calendario mensual desde datos de SQLite en `calendar_grid.py`
- [x] 6.2 Implement edición directa de tareas (inline o modal) con persistencia en SQLite
- [x] 6.3 Implement mover tarea de un día a otro con actualización en base de datos
- [x] 6.4 Implement recuadros de Meta Cumplida Semanal al final de cada fila semanal
- [x] 6.5 Implement panel de Resumen Mensual con estadísticas (total, completadas, progreso)
- [x] 6.6 Implement navegación rápida al chat con atajo Ctrl + Enter
- [x] 7.1 Implement `src/gui/views/export_preview_view.py` — previsualización de eventos antes de exportar
- [x] 7.2 Implement generación y descarga de archivo .ics en carpeta `exports/` con timestamp
- [x] 7.3 Implement notificación de éxito con ruta del archivo e instrucciones para Google Calendar
- [x] 7.4 Conectar exportación con limpieza de chat del mes
- [x] 8.1 Implement detección de 100% de tareas completadas en un mes
- [x] 8.2 Implement prompt a IA para generar nombre y descripción de habilidad/insignia mensual
- [x] 8.3 Implement almacenamiento de habilidades en `data/profile.json` con mes, año, nombre, descripción y timestamp
- [x] 8.4 Implement visualización de portafolio de habilidades en `profile_view.py`
- [x] 9.1 Implement `src/main.py` — punto de entrada que detecta primer inicio vs inicio normal, carga perfil y lanza ventana principal
- [x] 9.2 Integrar todas las vistas en `main_window.py` con navegación fluida
- [x] 9.3 Implement manejo global de excepciones y cierre graceful de la aplicación
- [x] 9.4 Realizar prueba end-to-end: onboarding → chat → calendario → exportación .ics
- [x] 10.1 Crear/integrar asset de logo de lobo en Pixel Art (`assets/wolf_logo.png`)
- [x] 10.2 Aplicar tema oscuro consistente en todos los componentes y vistas
- [x] 10.3 Revisar accesibilidad básica: contraste de texto, tooltips, feedback visual de botones
- [x] 10.4 Documentar instrucciones de instalación y uso en README.md
