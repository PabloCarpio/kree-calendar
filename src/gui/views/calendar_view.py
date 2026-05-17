"""Vista del calendario mensual con controles."""

import customtkinter as ctk
from typing import Callable, Any

from src.gui.components.calendar_grid import CalendarGrid


class CalendarView(ctk.CTkFrame):
    """Contenedor del calendario mensual con encabezado y acciones."""

    def __init__(
        self,
        master: ctk.CTk,
        year: int,
        month: int,
        tasks: list[dict[str, Any]],
        weekly_goals: list[dict[str, Any]],
        on_edit_task: Callable[[dict[str, Any]], None],
        on_move_task: Callable[[dict[str, Any]], None],
        on_export: Callable[[], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.configure(fg_color="#1e1e1e")

        # Header
        header = ctk.CTkFrame(self, fg_color="transparent", height=40)
        header.pack(padx=15, pady=(15, 5), fill="x")
        header.pack_propagate(False)

        month_name = [
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
        ][month - 1]
        ctk.CTkLabel(header, text=f"{month_name} {year}", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff").pack(side="left")

        ctk.CTkButton(
            header,
            text="Exportar a Google Calendar",
            command=on_export,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=12, weight="bold"),
            corner_radius=8,
        ).pack(side="right")

        # Grid
        self.grid = CalendarGrid(
            self,
            year=year,
            month=month,
            tasks=tasks,
            weekly_goals=weekly_goals,
            on_edit_task=on_edit_task,
            on_move_task=on_move_task,
        )
        self.grid.pack(padx=15, pady=10, fill="both", expand=True)
