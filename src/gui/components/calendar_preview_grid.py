"""Calendario mensual simplificado de solo lectura para previsualizacion."""

import calendar
import customtkinter as ctk
from typing import Any


class CalendarPreviewGrid(ctk.CTkFrame):
    """Grid mensual simplificado de solo lectura con tareas mostradas como etiquetas."""

    def __init__(
        self,
        master: ctk.CTk,
        year: int,
        month: int,
        tasks: list[dict[str, Any]],
        title: str,
        accent_color: str = "#00d4aa",
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=12, **kwargs)
        self.year = year
        self.month = month
        self.tasks = tasks
        self.title = title
        self.accent_color = accent_color
        self.configure(fg_color="#1e1e1e")

        self.day_names = ["Lun", "Mar", "Mié", "Jue", "Vie", "Sáb", "Dom"]

        self._build_header()
        self._build_grid()
        self._build_summary()

    def _build_header(self) -> None:
        header = ctk.CTkFrame(self, fg_color="transparent", height=30)
        header.pack(padx=10, pady=(10, 5), fill="x")

        ctk.CTkLabel(
            header,
            text=self.title,
            font=ctk.CTkFont(size=14, weight="bold"),
            text_color=self.accent_color,
        ).pack(anchor="w", padx=5)

        days_row = ctk.CTkFrame(self, fg_color="transparent", height=25)
        days_row.pack(padx=10, pady=(0, 5), fill="x")
        for day in self.day_names:
            lbl = ctk.CTkLabel(
                days_row,
                text=day,
                font=ctk.CTkFont(size=10, weight="bold"),
                text_color="#888888",
                width=60,
            )
            lbl.pack(side="left", padx=1)

    def _build_grid(self) -> None:
        cal = calendar.Calendar(firstweekday=0)
        weeks = cal.monthdayscalendar(self.year, self.month)

        self.grid_frame = ctk.CTkFrame(self, fg_color="transparent")
        self.grid_frame.pack(padx=10, pady=5, fill="both", expand=True)

        for week in weeks:
            row_frame = ctk.CTkFrame(self.grid_frame, fg_color="transparent")
            row_frame.pack(fill="x", pady=1)

            for day in week:
                if day == 0:
                    cell = ctk.CTkFrame(row_frame, fg_color="#161616", width=60, height=70, corner_radius=4)
                    cell.pack(side="left", padx=1)
                    cell.pack_propagate(False)
                else:
                    cell = self._create_day_cell(row_frame, day)
                    cell.pack(side="left", padx=1, fill="y")

    def _create_day_cell(self, parent: ctk.CTkFrame, day: int) -> ctk.CTkFrame:
        cell = ctk.CTkFrame(parent, fg_color="#252525", width=60, height=70, corner_radius=4)
        cell.pack_propagate(False)

        ctk.CTkLabel(
            cell,
            text=str(day),
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="#ffffff",
        ).pack(anchor="nw", padx=4, pady=2)

        day_tasks = [t for t in self.tasks if t.get("day") == day]
        for task in day_tasks[:2]:  # Mostrar maximo 2 tareas por dia
            task_lbl = ctk.CTkLabel(
                cell,
                text=f"• {task.get('title', '')[:12]}",
                font=ctk.CTkFont(size=8),
                text_color=self.accent_color,
                wraplength=55,
                anchor="w",
            )
            task_lbl.pack(anchor="nw", padx=4, pady=0)

            # Tooltip simple
            if task.get("description"):
                tooltip_text = f"{task.get('title')}\n{task.get('description')}"
            else:
                tooltip_text = task.get("title", "")
            self._add_tooltip(task_lbl, tooltip_text)

        if len(day_tasks) > 2:
            ctk.CTkLabel(
                cell,
                text=f"+{len(day_tasks) - 2}",
                font=ctk.CTkFont(size=8),
                text_color="#666666",
            ).pack(anchor="nw", padx=4)

        return cell

    def _add_tooltip(self, widget: ctk.CTkLabel, text: str) -> None:
        """Agrega un tooltip simple al widget."""
        def on_enter(event: Any) -> None:
            x = widget.winfo_rootx() + 20
            y = widget.winfo_rooty() + 20
            self.tooltip = ctk.CTkToplevel(widget)
            self.tooltip.wm_overrideredirect(True)
            self.tooltip.wm_geometry(f"+{x}+{y}")
            ctk.CTkLabel(
                self.tooltip,
                text=text,
                font=ctk.CTkFont(size=10),
                text_color="#ffffff",
                fg_color="#333333",
                corner_radius=6,
                padx=8,
                pady=4,
            ).pack()

        def on_leave(event: Any) -> None:
            if hasattr(self, "tooltip") and self.tooltip:
                self.tooltip.destroy()
                self.tooltip = None

        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)

    def _build_summary(self) -> None:
        total = len(self.tasks)
        occupied_days = len({t.get("day") for t in self.tasks if t.get("day")})

        summary = ctk.CTkFrame(self, fg_color="#161616", corner_radius=6, height=35)
        summary.pack(padx=10, pady=(5, 10), fill="x")
        summary.pack_propagate(False)

        ctk.CTkLabel(
            summary,
            text=f"Tareas: {total}  |  Días ocupados: {occupied_days}",
            font=ctk.CTkFont(size=11),
            text_color="#888888",
        ).pack(side="left", padx=10, pady=8)
