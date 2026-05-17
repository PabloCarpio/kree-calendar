"""Grid mensual con tareas, metas semanales y resumen."""

import calendar
import customtkinter as ctk
from typing import Callable, Any


class CalendarGrid(ctk.CTkFrame):
    """Grid mensual interactivo con tareas y metas semanales."""

    def __init__(
        self,
        master: ctk.CTk,
        year: int,
        month: int,
        tasks: list[dict[str, Any]],
        weekly_goals: list[dict[str, Any]],
        on_edit_task: Callable[[dict[str, Any]], None],
        on_move_task: Callable[[dict[str, Any]], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=12, **kwargs)
        self.year = year
        self.month = month
        self.tasks = tasks
        self.weekly_goals = weekly_goals
        self.on_edit_task = on_edit_task
        self.on_move_task = on_move_task
        self.configure(fg_color="#1e1e1e")

        self.day_names = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]
        self._build_header()
        self._build_grid()
        self._build_summary()

    def _build_header(self) -> None:
        header = ctk.CTkFrame(self, fg_color="transparent", height=30)
        header.pack(padx=10, pady=(10, 5), fill="x")
        for day in self.day_names:
            lbl = ctk.CTkLabel(
                header,
                text=day,
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color="#888888",
                width=120,
            )
            lbl.pack(side="left", padx=2)
        # Columna de meta semanal
        ctk.CTkLabel(header, text="Meta Semanal", font=ctk.CTkFont(size=12, weight="bold"), text_color="#00d4aa", width=140).pack(side="left", padx=2)

    def _build_grid(self) -> None:
        cal = calendar.Calendar(firstweekday=0)
        weeks = cal.monthdayscalendar(self.year, self.month)

        self.grid_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.grid_frame.pack(padx=10, pady=5, fill="both", expand=True)

        for week_idx, week in enumerate(weeks):
            row_frame = ctk.CTkFrame(self.grid_frame, fg_color="transparent")
            row_frame.pack(fill="x", pady=2)

            for day in week:
                if day == 0:
                    cell = ctk.CTkFrame(row_frame, fg_color="#161616", width=120, height=100, corner_radius=6)
                    cell.pack(side="left", padx=2)
                    cell.pack_propagate(False)
                else:
                    cell = self._create_day_cell(row_frame, day)
                    cell.pack(side="left", padx=2, fill="y")

            # Meta semanal
            goal_text = "Sin meta definida"
            for wg in self.weekly_goals:
                if wg.get("week_number") == week_idx + 1:
                    goal_text = wg.get("goal", "Sin meta definida")
                    break
            goal_cell = ctk.CTkFrame(row_frame, fg_color="#252525", width=140, height=100, corner_radius=6)
            goal_cell.pack(side="left", padx=2)
            goal_cell.pack_propagate(False)
            ctk.CTkLabel(goal_cell, text=goal_text, font=ctk.CTkFont(size=10), text_color="#cccccc", wraplength=130).pack(padx=5, pady=5)

    def _create_day_cell(self, parent: ctk.CTkFrame, day: int) -> ctk.CTkFrame:
        cell = ctk.CTkFrame(parent, fg_color="#252525", width=120, height=100, corner_radius=6)
        cell.pack_propagate(False)

        ctk.CTkLabel(cell, text=str(day), font=ctk.CTkFont(size=14, weight="bold"), text_color="#ffffff").pack(anchor="nw", padx=6, pady=4)

        day_tasks = [t for t in self.tasks if t.get("day") == day]
        for task in day_tasks:
            task_lbl = ctk.CTkLabel(
                cell,
                text=f"• {task.get('title', '')}",
                font=ctk.CTkFont(size=10),
                text_color="#00d4aa" if task.get("completed") else "#cccccc",
                wraplength=110,
                anchor="w",
            )
            task_lbl.pack(anchor="nw", padx=6, pady=1)
            task_lbl.bind("<Button-1>", lambda e, t=task: self.on_edit_task(t))

        return cell

    def _build_summary(self) -> None:
        total = len(self.tasks)
        completed = sum(1 for t in self.tasks if t.get("completed"))
        progress = (completed / total * 100) if total else 0

        summary = ctk.CTkFrame(self, fg_color="#161616", corner_radius=8, height=60)
        summary.pack(padx=10, pady=(5, 10), fill="x")
        summary.pack_propagate(False)

        ctk.CTkLabel(summary, text="Resumen Mensual", font=ctk.CTkFont(size=14, weight="bold"), text_color="#ffffff").pack(side="left", padx=15, pady=10)
        ctk.CTkLabel(summary, text=f"Total: {total}", font=ctk.CTkFont(size=12), text_color="#888888").pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(summary, text=f"Completadas: {completed}", font=ctk.CTkFont(size=12), text_color="#00d4aa").pack(side="left", padx=10, pady=10)
        ctk.CTkLabel(summary, text=f"Progreso: {progress:.0f}%", font=ctk.CTkFont(size=12), text_color="#ffffff").pack(side="left", padx=10, pady=10)
