## Why

Kree_Calendar nace de la necesidad de unificar la planificación mensual visual con un asistente de IA de alto rendimiento que actúe como mentor ejecutivo. Las herramientas actuales de calendario carecen de personalidad, inteligencia adaptativa y gamificación, mientras que los asistentes de IA no integran planificación visual ni exportación a sistemas de calendario estándar. Este proyecto resuelve esa brecha ofreciendo una aplicación de escritorio oscura, ligera y local que combina coaching de IA (estilo Tony Stark), calendario mensual interactivo, exportación .ics a Google Calendar y un sistema de habilidades tipo RPG para motivar al usuario.

## What Changes

- **Nueva aplicación de escritorio completa**: Construcción desde cero de Kree_Calendar como aplicación Python 3.10+ con GUI oscura moderna.
- **Sistema de Onboarding y Perfil**: Flujo inicial de configuración obligatoria con API Key de OpenCode Go y entrevista de rutina para capturar horarios, metas y tiempos de descanso.
- **Motor de IA integrado**: Cliente de API con System Prompt de personalidad Tony Stark (coach ejecutivo sarcástico y empático) para planificación mensual, filtro de sobrecarga y generación de propuestas de calendario.
- **Calendario visual mensual interactivo**: Grid de días con tareas, metas semanales, resumen mensual, edición directa de tareas y arrastre entre días.
- **Generador de archivos .ics**: Exportación nativa compatible con Google Calendar tras la aprobación del usuario.
- **Sistema de Gamificación (Habilidades)**: Al completar un mes, la IA genera una insignia/habilidad nueva que se almacena en el perfil del usuario.
- **Dashboard de Perfil RPG**: Visualización maquetada (mockup) con gráfico de radar de 8 ejes (Disciplina, Mentalidad de Crecimiento, Inteligencia Social, Control Emocional, Ambición/Visión, Responsabilidad Financiera, Salud y Energía, Integridad).
- **Persistencia local**: Base de datos SQLite/JSON para perfil, calendarios históricos y sesiones.

## Capabilities

### New Capabilities
- `onboarding-profile`: Flujo de primer inicio, captura de API Key, entrevista de rutina y persistencia del perfil del usuario.
- `ai-coach-engine`: Integración con API de OpenCode Go, gestión de prompts, personalidad Tony Stark, procesamiento de metas mensuales y generación de propuestas de calendario.
- `calendar-grid`: Visualización mensual interactiva, edición de tareas, metas semanales, resumen mensual y navegación por meses.
- `ics-export`: Generación y descarga de archivos .ics compatibles con Google Calendar.
- `gamification-skills`: Sistema de habilidades, insignias mensuales generadas por IA y almacenamiento en el perfil.
- `profile-dashboard`: Vista de perfil con gráfico de radar de 8 ejes en modo mockup visual.
- `gui-framework`: Infraestructura de GUI oscura, ventana principal, sidebar, navegación entre vistas y componentes reutilizables.

### Modified Capabilities
- *(Ninguno - proyecto nuevo desde cero)*

## Impact

- **Nuevo stack tecnológico**: Python 3.10+, CustomTkinter o PyQt6, SQLite, requests, matplotlib.
- **Dependencia externa**: Requiere API Key de OpenCode Go para funcionar.
- **Arquitectura de archivos**: Creación completa de la estructura de directorios `kree_calendar/` con módulos `core/`, `gui/` y `data/`.
- **Base de datos local**: Introducción de SQLite/JSON para persistencia de sesiones, perfiles y calendarios históricos.
- **No breaking changes**: Es un proyecto greenfield sin código existente que modificar.
