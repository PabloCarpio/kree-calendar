"""Lógica de persistencia de calendarios y tareas en SQLite."""

import os
import sqlite3
from datetime import datetime
from typing import Any

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "kree_calendar.db")


class CalendarEngine:
    """Gestiona calendarios, tareas, metas semanales e historial de chat."""

    def __init__(self, db_path: str = DB_PATH) -> None:
        self.db_path = db_path
        self._ensure_db()

    def _ensure_db(self) -> None:
        if not os.path.exists(self.db_path):
            # Ejecutar script de inicialización
            import subprocess
            init_script = os.path.join(os.path.dirname(__file__), "..", "..", "data", "init_db.py")
            subprocess.run(["python", init_script], check=True)

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)

    # --- Calendars ---

    def get_or_create_calendar(self, year: int, month: int) -> int:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("SELECT id FROM calendars WHERE year=? AND month=?", (year, month))
        row = cursor.fetchone()
        if row:
            conn.close()
            return row[0]
        now = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO calendars (year, month, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (year, month, now, now),
        )
        conn.commit()
        cal_id = cursor.lastrowid
        conn.close()
        return cal_id

    def get_calendar(self, year: int, month: int) -> dict[str, Any] | None:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM calendars WHERE year=? AND month=?", (year, month))
        row = cursor.fetchone()
        conn.close()
        if not row:
            return None
        return dict(zip([c[0] for c in cursor.description], row))

    def save_proposals(self, year: int, month: int, proposal_a: str, proposal_b: str) -> None:
        conn = self._connect()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            "UPDATE calendars SET proposal_a=?, proposal_b=?, updated_at=? WHERE year=? AND month=?",
            (proposal_a, proposal_b, now, year, month),
        )
        conn.commit()
        conn.close()

    def select_proposal(self, year: int, month: int, choice: str) -> None:
        conn = self._connect()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            "UPDATE calendars SET selected_proposal=?, updated_at=? WHERE year=? AND month=?",
            (choice, now, year, month),
        )
        conn.commit()
        conn.close()

    # --- Tasks ---

    def add_task(self, calendar_id: int, day: int, title: str, description: str = "") -> int:
        conn = self._connect()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO tasks (calendar_id, day, title, description, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
            (calendar_id, day, title, description, now, now),
        )
        conn.commit()
        task_id = cursor.lastrowid
        conn.close()
        return task_id

    def get_tasks(self, calendar_id: int, day: int | None = None) -> list[dict[str, Any]]:
        conn = self._connect()
        cursor = conn.cursor()
        if day is not None:
            cursor.execute("SELECT * FROM tasks WHERE calendar_id=? AND day=? ORDER BY id", (calendar_id, day))
        else:
            cursor.execute("SELECT * FROM tasks WHERE calendar_id=? ORDER BY day, id", (calendar_id,))
        rows = cursor.fetchall()
        cols = [c[0] for c in cursor.description]
        conn.close()
        return [dict(zip(cols, row)) for row in rows]

    def update_task(self, task_id: int, title: str | None = None, description: str | None = None, day: int | None = None, completed: int | None = None) -> None:
        conn = self._connect()
        cursor = conn.cursor()
        fields = []
        values = []
        if title is not None:
            fields.append("title=?")
            values.append(title)
        if description is not None:
            fields.append("description=?")
            values.append(description)
        if day is not None:
            fields.append("day=?")
            values.append(day)
        if completed is not None:
            fields.append("completed=?")
            values.append(completed)
        fields.append("updated_at=?")
        values.append(datetime.now().isoformat())
        values.append(task_id)
        cursor.execute(f"UPDATE tasks SET {', '.join(fields)} WHERE id=?", values)
        conn.commit()
        conn.close()

    def delete_task(self, task_id: int) -> None:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM tasks WHERE id=?", (task_id,))
        conn.commit()
        conn.close()

    def get_task_stats(self, calendar_id: int) -> dict[str, Any]:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM tasks WHERE calendar_id=?", (calendar_id,))
        total = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM tasks WHERE calendar_id=? AND completed=1", (calendar_id,))
        completed = cursor.fetchone()[0]
        conn.close()
        return {"total": total, "completed": completed, "progress": (completed / total * 100) if total else 0}

    def is_month_fully_completed(self, calendar_id: int) -> bool:
        stats = self.get_task_stats(calendar_id)
        return stats["total"] > 0 and stats["total"] == stats["completed"]

    # --- Chat History ---

    def add_chat_message(self, year: int, month: int, role: str, content: str) -> None:
        conn = self._connect()
        cursor = conn.cursor()
        now = datetime.now().isoformat()
        cursor.execute(
            "INSERT INTO chat_history (year, month, role, content, created_at) VALUES (?, ?, ?, ?, ?)",
            (year, month, role, content, now),
        )
        conn.commit()
        conn.close()

    def get_chat_history(self, year: int, month: int) -> list[dict[str, Any]]:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute(
            "SELECT role, content FROM chat_history WHERE year=? AND month=? ORDER BY id",
            (year, month),
        )
        rows = cursor.fetchall()
        conn.close()
        return [{"role": row[0], "content": row[1]} for row in rows]

    def clear_chat_history(self, year: int, month: int) -> None:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM chat_history WHERE year=? AND month=?", (year, month))
        conn.commit()
        conn.close()

    # --- Weekly Goals ---

    def set_weekly_goal(self, calendar_id: int, week_number: int, goal: str) -> None:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO weekly_goals (calendar_id, week_number, goal) VALUES (?, ?, ?)",
            (calendar_id, week_number, goal),
        )
        conn.commit()
        conn.close()

    def get_weekly_goals(self, calendar_id: int) -> list[dict[str, Any]]:
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM weekly_goals WHERE calendar_id=? ORDER BY week_number", (calendar_id,))
        rows = cursor.fetchall()
        cols = [c[0] for c in cursor.description]
        conn.close()
        return [dict(zip(cols, row)) for row in rows]
