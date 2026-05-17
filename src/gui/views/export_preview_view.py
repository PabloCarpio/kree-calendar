"""Vista de previsualización de eventos antes de exportar a .ics."""

import customtkinter as ctk
from typing import Callable, Any


class ExportPreviewView(ctk.CTkFrame):
    """Muestra los eventos a exportar y permite confirmar."""

    def __init__(
        self,
        master: ctk.CTk,
        tasks: list[dict[str, Any]],
        on_confirm: Callable[[], None],
        on_cancel: Callable[[], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.on_confirm = on_confirm
        self.on_cancel = on_cancel
        self.configure(fg_color="#1e1e1e")

        ctk.CTkLabel(
            self,
            text="Previsualización de Exportación",
            font=ctk.CTkFont(size=18, weight="bold"),
            text_color="#ffffff",
        ).pack(pady=(20, 10))

        ctk.CTkLabel(
            self,
            text=f"Total de eventos a exportar: {len(tasks)}",
            font=ctk.CTkFont(size=13),
            text_color="#aaaaaa",
        ).pack(pady=5)

        scroll = ctk.CTkScrollableFrame(self, fg_color="#252525", corner_radius=8, width=600, height=350)
        scroll.pack(padx=20, pady=10, fill="both", expand=True)

        for task in tasks:
            day = task.get("day", "?")
            title = task.get("title", "Sin título")
            ctk.CTkLabel(
                scroll,
                text=f"Día {day}: {title}",
                font=ctk.CTkFont(size=12),
                text_color="#cccccc",
                anchor="w",
            ).pack(pady=2, padx=10, fill="x")

        btn_frame = ctk.CTkFrame(self, fg_color="transparent")
        btn_frame.pack(pady=15)

        ctk.CTkButton(
            btn_frame,
            text="Cancelar",
            width=120,
            command=self.on_cancel,
            fg_color="#444444",
            hover_color="#555555",
            text_color="#ffffff",
            font=ctk.CTkFont(size=13),
            corner_radius=8,
        ).pack(side="left", padx=10)

        ctk.CTkButton(
            btn_frame,
            text="Confirmar y Exportar",
            width=180,
            command=self.on_confirm,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=8,
        ).pack(side="left", padx=10)
