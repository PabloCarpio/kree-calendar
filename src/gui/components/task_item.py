"""Widget reutilizable para representar una tarea."""

import customtkinter as ctk
from typing import Callable, Any


class TaskItem(ctk.CTkFrame):
    """Widget de tarea con opciones de editar y mover."""

    def __init__(
        self,
        master: ctk.CTk,
        task: dict[str, Any],
        on_edit: Callable[[dict[str, Any]], None],
        on_move: Callable[[dict[str, Any]], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=6, **kwargs)
        self.task = task
        self.on_edit = on_edit
        self.on_move = on_move
        self.configure(fg_color="#252525", height=32)
        self.pack_propagate(False)

        title = task.get("title", "Sin título")
        completed = bool(task.get("completed"))
        text_color = "#888888" if completed else "#ffffff"
        strike = "overstrike" if completed else "normal"

        self.lbl = ctk.CTkLabel(
            self,
            text=title,
            font=ctk.CTkFont(size=12, slant=strike),
            text_color=text_color,
            anchor="w",
        )
        self.lbl.pack(side="left", padx=(10, 5), pady=5, fill="x", expand=True)
        self.lbl.bind("<Button-1>", lambda e: self.on_edit(self.task))

        self.btn_move = ctk.CTkButton(
            self,
            text="Mover",
            width=50,
            height=20,
            command=lambda: self.on_move(self.task),
            fg_color="transparent",
            hover_color="#333333",
            text_color="#00d4aa",
            font=ctk.CTkFont(size=10),
            corner_radius=4,
        )
        self.btn_move.pack(side="right", padx=(0, 5), pady=5)
