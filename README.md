# Kree Calendar

Aplicación de escritorio de planificación mensual con asistente de IA de alto rendimiento (estilo Tony Stark), calendario visual interactivo, exportación a Google Calendar (.ics) y sistema de gamificación tipo RPG.

## Características

- **Onboarding guiado**: Configuración inicial de API Key de OpenCode Go y entrevista de rutina personalizada.
- **Coach IA (Tony Stark)**: Planificación mensual con personalidad sarcástica, empática y directiva.
- **Calendario visual mensual**: Grid interactivo con tareas, metas semanales, resumen mensual y edición directa.
- **Exportación .ics**: Compatible con Google Calendar, Outlook y Apple Calendar.
- **Gamificación**: Sistema de habilidades e insignias generadas por IA al completar el 100% de un mes.
- **Perfil RPG**: Visualización con gráfico de radar de 8 ejes (mockup visual en fase inicial).

## Requisitos

- Python 3.10+
- API Key de [OpenCode Go](https://opencode.ai)

## Instalación

1. Clona o descarga este repositorio.
2. Instala las dependencias:

```bash
pip install -r requirements.txt
```

3. Ejecuta la aplicación:

```bash
python src/main.py
```

4. En el primer inicio, ingresa tu API Key de OpenCode Go y completa la entrevista de rutina.

## Uso

1. **Planificación**: Usa el chat central para conversar con Kree sobre tus metas del mes. Presiona `Ctrl + Enter` para volver al chat en cualquier momento.
2. **Calendario**: Selecciona un mes desde el sidebar para ver y editar tareas. Arrastra o edita directamente.
3. **Exportar**: Desde la vista de calendario, presiona "Exportar a Google Calendar" para generar el archivo `.ics`.
4. **Perfil**: Revisa tus habilidades desbloqueadas y tu ficha de personaje en la pestaña de perfil.

## Estructura del Proyecto

```
kree_calendar/
├── assets/              # Imágenes y recursos
├── data/                # SQLite y JSON locales
├── exports/             # Archivos .ics generados
├── src/
│   ├── core/            # Lógica de negocio (IA, persistencia, exportación)
│   ├── gui/
│   │   ├── components/  # Widgets reutilizables
│   │   ├── views/       # Pantallas completas
│   │   └── main_window.py
│   └── main.py          # Punto de entrada
├── .cursorrules         # Reglas de desarrollo para IA
└── requirements.txt
```

## Notas

- La aplicación funciona completamente offline excepto por las llamadas a la API de OpenCode Go.
- Los datos se almacenan localmente en `data/profile.json` y `data/kree_calendar.db`.

## Licencia

Uso personal. Proyecto en desarrollo activo.
