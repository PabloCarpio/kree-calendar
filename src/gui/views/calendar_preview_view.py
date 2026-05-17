"""Vista de previsualizacion de calendarios con Propuesta A y Propuesta B."""

import customtkinter as ctk
from typing import Callable, Any

from src.gui.components.calendar_preview_grid import CalendarPreviewGrid


class CalendarPreviewView(ctk.CTkFrame):
    """Vista split-screen con dos propuestas de calendario lado a lado."""

    def __init__(
        self,
        master: ctk.CTk,
        year: int,
        month: int,
        proposal_a: dict[str, Any],
        proposal_b: dict[str, Any],
        on_accept_a: Callable[[], None],
        on_accept_b: Callable[[], None],
        on_cancel: Callable[[], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.on_accept_a = on_accept_a
        self.on_accept_b = on_accept_b
        self.on_cancel = on_cancel
        self.configure(fg_color="#1e1e1e")

        # Header
        header = ctk.CTkFrame(self, fg_color="transparent", height=50)
        header.pack(padx=15, pady=(15, 5), fill="x")
        header.pack_propagate(False)

        ctk.CTkLabel(
            header,
            text="Previsualizacion de Propuestas",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#ffffff",
        ).pack(side="left")

        ctk.CTkLabel(
            header,
            text=f"{self._month_name(month)} {year}",
            font=ctk.CTkFont(size=14),
            text_color="#888888",
        ).pack(side="left", padx=15)

        # Split view
        split_frame = ctk.CTkFrame(self, fg_color="transparent")
        split_frame.pack(padx=15, pady=5, fill="both", expand=True)
        split_frame.grid_columnconfigure(0, weight=1)
        split_frame.grid_columnconfigure(1, weight=1)
        split_frame.grid_rowconfigure(0, weight=1)

        # Propuesta A
        left_frame = ctk.CTkFrame(split_frame, fg_color="#252525", corner_radius=12)
        left_frame.grid(row=0, column=0, padx=(0, 5), sticky="nsew")

        self.grid_a = CalendarPreviewGrid(
            left_frame,
            year=year,
            month=month,
            tasks=proposal_a.get("tasks", []),
            title="Propuesta A: Tu Plan",
            accent_color="#cccccc",
        )
        self.grid_a.pack(padx=5, pady=5, fill="both", expand=True)

        # Propuesta B
        right_frame = ctk.CTkFrame(split_frame, fg_color="#252525", corner_radius=12)
        right_frame.grid(row=0, column=1, padx=(5, 0), sticky="nsew")

        self.grid_b = CalendarPreviewGrid(
            right_frame,
            year=year,
            month=month,
            tasks=proposal_b.get("tasks", []),
            title="Propuesta B: Plan Optimizado por Kree",
            accent_color="#00d4aa",
        )
        self.grid_b.pack(padx=5, pady=5, fill="both", expand=True)

        # Botones de accion
        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(padx=15, pady=15)

        ctk.CTkButton(
            btn_frame,
            text="Cancelar / Volver al Chat",
            width=180,
            height=40,
            command=self.on_cancel,
            fg_color="#444444",
            hover_color="#555555",
            text_color="#ffffff",
            font=ctk.CTkFont(size=13),
            corner_radius=8,
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame,
            text="Aceptar Propuesta A",
            width=180,
            height=40,
            command=self.on_accept_a,
            fg_color="#cccccc",
            hover_color="#aaaaaa",
            text_color="#000000",
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=8,
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame,
            text="Aceptar Propuesta B",
            width=180,
            height=40,
            command=self.on_accept_b,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=8,
        ).pack(side="left", padx=10)

    @staticmethod
    def _month_name(month: int) -> str:
        names = [
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
        ]
        return names[month - 1]
