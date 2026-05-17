## Context

Kree_Calendar es una aplicación de escritorio greenfield que debe funcionar completamente offline excepto por la API de OpenCode Go. El usuario objetivo necesita una herramienta de planificación mensual con coaching de IA, exportación a Google Calendar y gamificación local. El proyecto se construye desde cero siguiendo una arquitectura modular en Python.

## Goals / Non-Goals

**Goals:**
- Arquitectura modular y mantenible con separación clara entre GUI, lógica de negocio e integración de IA.
- GUI oscura moderna y fluida que soporte múltiples vistas (Chat, Calendario, Perfil) con navegación rápida.
- Persistencia local robusta usando SQLite para datos estructurados y JSON para configuraciones simples.
- Integración segura con API de OpenCode Go mediante API Key almacenada localmente.
- Generación de archivos .ics estándar compatibles con Google Calendar.
- Sistema de gamificación local sin dependencias de red adicionales.

**Non-Goals:**
- Soporte multiusuario o sincronización en la nube.
- Versión web o móvil de la aplicación.
- Integración con calendarios distintos a Google Calendar (solo exportación .ics estándar).
- Gráfico de radar funcional con cálculo dinámico (fase inicial: mockup visual estático).

## Decisions

- **GUI Framework: CustomTkinter sobre PyQt6**
  - *Rationale*: CustomTkinter ofrece widgets oscuros nativos modernos sin la complejidad de licencias comerciales de PyQt6. Es más ligero, tiene curva de aprendizaje menor y se alinea con la simplicidad del proyecto. PyQt6 fue descartado por su mayor overhead y complejidad de despliegue.
  - *Alternativa considerada*: PyQt6 - más potente pero excesivo para este alcance.

- **Persistencia: SQLite + JSON híbrido**
  - *Rationale*: SQLite para calendarios mensuales y datos estructurados de tareas (consultas complejas, relaciones día-tarea). JSON para el perfil del usuario (estructura flexible que evoluciona con las habilidades y rutina). Esto evita migraciones complejas para datos de configuración.
  - *Alternativa considerada*: Solo JSON - descartado por falta de capacidad de query para el calendario. Solo SQLite - descartado por rigidez en la estructura del perfil.

- **Motor de IA: Cliente HTTP directo a OpenCode Go**
  - *Rationale*: En lugar de integrar un SDK pesado, se usa `requests` con un cliente personalizado que gestiona prompts, historial de conversación y parsing de respuestas. Esto mantiene la aplicación ligera y da control total sobre el System Prompt y la personalidad Tony Stark.
  - *Alternativa considerada*: SDK oficial de OpenCode - no disponible o muy pesado para desktop.

- **Arquitectura de GUI: MVC simplificado**
  - *Rationale*: La GUI se divide en `components/` (widgets reutilizables como ChatBox, CalendarGrid, RadarChart), `views/` (pantallas completas: ChatView, CalendarView, ProfileView) y `main_window.py` como controlador central. Esto facilita testing y mantenimiento.

- **Exportación .ics: Librería `icalendar`**
  - *Rationale*: Generación estándar y probada de archivos .ics sin reinventar la rueda. Compatible con Google Calendar, Outlook y Apple Calendar.
  - *Alternativa considerada*: Generación manual de strings - descartado por riesgo de incompatibilidades.

- **Gamificación: Almacenamiento local simple**
  - *Rationale*: Las habilidades se generan mediante prompt a la IA y se almacenan como objetos JSON en el perfil. No requiere backend propio ni servicios externos.

## Risks / Trade-offs

- **[Riesgo] Dependencia de API externa (OpenCode Go)** → *[Mitigación]* Manejo robusto de errores de red, timeouts configurables y mensajes claros al usuario si la API no responde. Cacheo local de respuestas críticas.
- **[Riesgo] Rendimiento de CustomTkinter con muchas tareas** → *[Mitigación]* Virtualización del grid de calendario si se detectan más de 100 tareas por mes. Lazy loading de vistas.
- **[Riesgo] Complejidad del parsing de respuestas de IA** → *[Mitigación]* Prompts estructurados con formatos de salida explícitos (JSON/schema). Validación de respuestas antes de aplicarlas al calendario.
- **[Riesgo] Seguridad de la API Key almacenada localmente** → *[Mitigación]* Almacenamiento en archivo local con permisos restringidos (solo usuario). Encriptación básica opcional en fase 2. No se comparte nunca en logs.
- **[Trade-off] Mockup visual del radar en fase 1** → Se sacrifica funcionalidad completa del perfil para acelerar el MVP. El radar será puramente visual estático en la primera versión.

## Migration Plan

- No aplica (proyecto greenfield sin despliegue previo). La instalación consiste en:
  1. Clonar/instalar en directorio local.
  2. Instalar dependencias desde `requirements.txt`.
  3. Ejecutar `main.py` para iniciar el onboarding.

## Open Questions

- ¿Se requiere soporte para múltiples idiomas en la interfaz (español/inglés) desde el MVP o es post-MVP?
- ¿El gráfico de radar debe implementarse con `matplotlib` embebido o con un canvas custom de CustomTkinter?
- ¿Se permite la exportación parcial de un mes (solo ciertos días) o siempre es el mes completo?
