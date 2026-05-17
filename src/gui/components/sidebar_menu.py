"""Sidebar de navegación con lista de meses y controles principales."""

import customtkinter as ctk
from typing import Callable


class SidebarMenu(ctk.CTkFrame):
    """Sidebar izquierdo con navegación por meses y acciones principales."""

    MONTHS = [
        "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
        "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
    ]

    def __init__(
        self,
        master: ctk.CTk,
        on_select_month: Callable[[int], None],
        on_continue_planning: Callable[[], None],
        on_profile: Callable[[], None],
        on_ai_settings: Callable[[], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, width=220, corner_radius=0, **kwargs)
        self.on_select_month = on_select_month
        self.on_continue_planning = on_continue_planning
        self.on_profile = on_profile
        self.on_ai_settings = on_ai_settings

        self.configure(fg_color="#161616")

        # Botón "Seguir Planificando"
        self.btn_planning = ctk.CTkButton(
            self,
            text="Seguir Planificando",
            command=self.on_continue_planning,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=8,
        )
        self.btn_planning.pack(pady=(20, 10), padx=15, fill="x")

        # Separador
        ctk.CTkFrame(self, height=2, fg_color="#2a2a2a").pack(padx=15, pady=5, fill="x")

        # Lista de meses
        self.month_buttons: list[ctk.CTkButton] = []
        for idx, month in enumerate(self.MONTHS, start=1):
            btn = ctk.CTkButton(
                self,
                text=month,
                command=lambda m=idx: self._handle_month_click(m),
                fg_color="transparent",
                hover_color="#252525",
                text_color="#cccccc",
                anchor="w",
                font=ctk.CTkFont(size=13),
                corner_radius=6,
            )
            btn.pack(pady=2, padx=15, fill="x")
            self.month_buttons.append(btn)

        # Separador inferior
        ctk.CTkFrame(self, height=2, fg_color="#2a2a2a").pack(padx=15, pady=10, fill="x")

        # Botón de perfil
        self.btn_profile = ctk.CTkButton(
            self,
            text="Perfil",
            command=self.on_profile,
            fg_color="transparent",
            hover_color="#252525",
            text_color="#00d4aa",
            anchor="w",
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=6,
        )
        self.btn_profile.pack(pady=5, padx=15, fill="x")

        # Boton de configuracion de IA
        self.btn_ai_settings = ctk.CTkButton(
            self,
            text="Configurar IA",
            command=self.on_ai_settings,
            fg_color="transparent",
            hover_color="#252525",
            text_color="#ffaa00",
            anchor="w",
            font=ctk.CTkFont(size=13),
            corner_radius=6,
        )
        self.btn_ai_settings.pack(pady=5, padx=15, fill="x")

        self.selected_month: int | None = None

    def _handle_month_click(self, month: int) -> None:
        self.selected_month = month
        for idx, btn in enumerate(self.month_buttons, start=1):
            if idx == month:
                btn.configure(fg_color="#252525", text_color="#ffffff")
            else:
                btn.configure(fg_color="transparent", text_color="#cccccc")
        self.on_select_month(month)

    def set_active_month(self, month: int) -> None:
        """Marca visualmente un mes como activo sin disparar el callback."""
        self.selected_month = month
        for idx, btn in enumerate(self.month_buttons, start=1):
            if idx == month:
                btn.configure(fg_color="#252525", text_color="#ffffff")
            else:
                btn.configure(fg_color="transparent", text_color="#cccccc")
