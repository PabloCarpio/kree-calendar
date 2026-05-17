ESPECIFICACIONES DEL PROYECTO: KREE_CALENDAR
1. VISIÓN GENERAL DEL SISTEMA
Kree_Calendar es una aplicación de escritorio con interfaz gráfica oscura (estilo Cursor/OpenCode) que combina un asistente de Inteligencia Artificial enfocado en desarrollo personal con un sistema de planificación mensual visualizable en forma de calendario. El sistema actúa como un mentor de alto rendimiento, optimiza la carga de trabajo del usuario para evitar el colapso, exporta la planeación a Google Calendar mediante archivos .ics y gamifica el progreso del usuario mediante un sistema de habilidades y un gráfico de radar en su perfil.

2. ARQUITECTURA TECNOLÓGICA (STACK RECOMENDADO)
Para garantizar velocidad, interfaz oscura nativa, persistencia local y ligereza:

Lenguaje: Python 3.10+ (Excelente para procesamiento de IA y manejo de datos).

Interfaz Gráfica (GUI): CustomTkinter o PyQt6 (Permiten temas oscuros nativos modernos, layouts fluidos y el renderizado del calendario visual).

Motor de IA: Integración con la API de OpenCode Go (LLM externo provisto por el usuario mediante una API Key).

Persistencia de Datos (Local): Carpeta raíz kree_calendar/ con base de datos ligera SQLite (o archivos JSON estructurados) para sesiones, perfil e historial de calendarios.

3. ARQUITECTURA DE ARCHIVOS Y DIRECTORIOS
Plaintext
kree_calendar/
├── data/
│   ├── profile.json         # Datos de rutina, API Key y habilidades del usuario
│   └── calendars.json       # Respaldos de los calendarios mensuales generados
├── src/
│   ├── core/
│   │   ├── ai_client.py     # Conexión y prompts (Personalidad Tony Stark)
│   │   └── ics_generator.py # Generador de archivos .ics compatibles con Google
│   ├── gui/
│   │   ├── components/      # Chat, Sidebar, RadarChart, CalendarGrid
│   │   ├── views/           # ChatView, CalendarView, ProfileView
│   │   └── main_window.py   # Controlador principal de la interfaz
│   └── main.py              # Punto de entrada de la aplicación
├── .cursorrules             # Instrucciones de desarrollo para el editor de IA
└── requirements.txt         # Dependencias (customtkinter, requests, matplotlib, etc.)
4. FLUJO DE USUARIO Y CICLO DE VIDA (PASO A PASO)
Fase 1: Onboarding y Configuración Inicial (Primer Inicio)
Bloqueo de API: El programa solicita obligatoriamente la API Key de OpenCode Go. No se puede avanzar sin ella.

Entrevista de Rutina: La IA ejecuta un cuestionario estructurado que guarda en profile.json:

Estudios y horarios.

Trabajo y horarios.

Metas a largo plazo, sueños y qué se propone lograr al finalizar el mes.

Tiempos obligatorios de descanso (sueño, desayuno, almuerzo, cena).

Fase 2: El Chat de Planificación Mensual
Diseño Visual: Interfaz oscura. En el centro, el recuadro de chat limpio con el logo de la cabeza de un lobo en arte píxel (Pixel Art) en la parte superior.

Sidebar Izquierdo: Menú en cascada con los meses del año (Enero, Febrero, Marzo, etc.). En la parte superior de los meses, un botón permanente: "Seguir Planificando".

Dinámica del Chat (El Coach Stark): El usuario escribe sus metas e ideas sueltas para el mes. La IA procesa la información cruzándola obligatoriamente con la rutina del archivo de perfil.

Filtro de Sobrecarga: Si el usuario pide demasiadas cosas, la IA actúa como un psicólogo/coach experto y frena al usuario de forma directa y sarcástica ("Hey, frena un poco, Stark no construyó el Mark 1 en un día. No te va a dar el tiempo y vas a colapsar. Vamos a recortar esto").

Fase 3: Generación del Calendario e Interfaz de Doble Propuesta
Al finalizar la negociación en el chat, la IA procesa todo y genera dos propuestas de calendario en paralelo:

Propuesta A (Fiel): Estrictamente lo que el usuario pidió, adaptado a sus horarios libres.

Propuesta B (Optimizada/Mentor): Lo que el usuario pidió + sugerencias de la IA (habilidades extra, optimizaciones de tiempo, eliminación de tareas redundantes para acelerar el crecimiento personal).

Fase 4: La Ventana del Calendario (Dashboard Visual)
Al hacer clic en un mes del Sidebar (o aprobar el chat), la pantalla central cambia drásticamente (pestaña nueva en el espacio central, manteniendo el Sidebar):

Vista 1 (Por defecto): Un calendario mensual completo. Cada celda de día contiene el número y una lista de tareas pendientes. Al final de cada semana (a la derecha del sábado/domingo), hay un recuadro que muestra la Meta Cumplida Semanal. En la parte inferior del calendario, hay un panel de Resumen Mensual que detalla el logro global del mes.

Vista 2: Botón en la esquina superior derecha que cambia a una pantalla en blanco con el texto "Próximamente".

Edición Directa: El usuario puede hacer clic en cualquier tarea del calendario para editar su texto o arrastrarla/cambiarla de día si no le parece correcta.

Interacciones Rápidas: El usuario puede pulsar Ctrl + Enter o dar clic en "Seguir Planificando" en el Sidebar para regresar instantáneamente al chat.

Fase 5: Exportación y Cierre de Ciclo
Una vez el usuario está conforme con el calendario (Propuesta A o B), se muestra una previsualización de los eventos.

Al confirmar, el sistema genera y descarga un archivo .ics en la carpeta local, optimizado para ser importado directamente en Google Calendar.

Limpia de Historial: Tras la exportación exitosa, el chat actual del mes se borra por completo, regresando a su estado inicial en blanco con el lobo Pixel Art, listo para el próximo mes. Sin embargo, el usuario puede volver a interactuar con el chat en cualquier momento del mes para inyectar tareas o metas de última hora mediante una previsualización rápida.

Fase 6: Fin de Mes y Gamificación (Sistema de Habilidades)
Cuando se marcan todas las tareas de un mes como completadas, el sistema actualiza el apartado de Perfil:

Agrega una nueva habilidad al portafolio local del usuario con una insignia generada por la IA: "El mes de [Mes] completó las siguientes tareas y logró la habilidad: [Nombre Asignado por IA]".

5. DIRECTRICES DE PERSONALIDAD DE LA IA (PROMPT SÉNIOR)
El motor de IA de OpenCode Go debe estar configurado bajo el siguiente System Prompt estricto:

Rol: Psicólogo de alto rendimiento, Gestor de proyectos de vida, Mentor/Coach ejecutivo.

Tono: Altamente empático pero profundamente sarcástico, eufórico, seguro de sí mismo. Inspirado en la personalidad de Tony Stark (Iron Man). directivo de nivel CEO.

Método de Respuesta: Directo al grano, sin rodeos, utilizando analogías empresariales, ejemplos de ingeniería o automovilismo, y priorizando siempre la salud mental, la ambición económica y el crecimiento constante del usuario.

6. LA PESTAÑA DE PERFIL (MÓDULO VISUAL FUTURO)
Visualizará la ficha técnica del usuario como si fuera un personaje de RPG de negocios. Incluirá:

Gráfico de Radar / Araña de 8 ejes para medir el estado actual del usuario en:

Disciplina

Mentalidad de Crecimiento

Inteligencia Social

Control Emocional

Ambición / Visión

Responsabilidad Financiera

Salud y Energía

Integridad

Estado actual del módulo: Interfaz maquetada en modo oscuro (Mockup visual), no funcional por ahora.
