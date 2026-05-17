"""Generador de archivos .ics compatibles con Google Calendar."""

import os
from datetime import datetime, timedelta
from typing import Any

from icalendar import Calendar, Event
import pytz

TIMEZONE = pytz.timezone("America/Mexico_City")


def generate_ics(
    tasks: list[dict[str, Any]],
    year: int,
    month: int,
    filename: str | None = None,
) -> str:
    """Genera un archivo .ics con las tareas proporcionadas.

    Args:
        tasks: Lista de tareas con claves 'day', 'title', 'description'.
        year: Año del calendario.
        month: Mes del calendario.
        filename: Nombre opcional del archivo; si no se provee, usa timestamp.

    Returns:
        Ruta absoluta del archivo .ics generado.
    """
    cal = Calendar()
    cal.add("prodid", "-//Kree Calendar//mxm//")
    cal.add("version", "2.0")
    cal.add("calscale", "GREGORIAN")
    cal.add("method", "PUBLISH")
    cal.add("x-wr-calname", f"Kree Calendar {month:02d}-{year}")
    cal.add("x-wr-timezone", str(TIMEZONE))

    for task in tasks:
        day = int(task["day"])
        title = task.get("title", "Sin título")
        description = task.get("description", "")

        dt_start = TIMEZONE.localize(datetime(year, month, day, 9, 0, 0))
        dt_end = dt_start + timedelta(hours=1)

        event = Event()
        event.add("summary", title)
        event.add("dtstart", dt_start)
        event.add("dtend", dt_end)
        event.add("description", description)
        event.add("dtstamp", datetime.now(TIMEZONE))
        event.add("created", datetime.now(TIMEZONE))
        event.add("uid", f"kree-{year}{month:02d}{day:02d}-{task.get('id', id(task))}@kree.local")
        cal.add_component(event)

    exports_dir = os.path.join(os.path.dirname(__file__), "..", "..", "exports")
    os.makedirs(exports_dir, exist_ok=True)

    if not filename:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"kree_calendar_{year}{month:02d}_{ts}.ics"

    filepath = os.path.join(exports_dir, filename)
    with open(filepath, "wb") as f:
        f.write(cal.to_ical())

    return os.path.abspath(filepath)
