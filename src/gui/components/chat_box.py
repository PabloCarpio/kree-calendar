"""Componente de chat con burbujas de mensaje y entrada de texto."""

import customtkinter as ctk
from typing import Callable


class ChatBox(ctk.CTkFrame):
    """Área de chat con scroll, burbujas de mensajes e input."""

    def __init__(
        self,
        master: ctk.CTk,
        on_send: Callable[[str], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=12, **kwargs)
        self.on_send = on_send
        self.configure(fg_color="#1e1e1e")

        # Área de mensajes con scroll
        self.scroll_frame = ctk.CTkScrollableFrame(self, fg_color="#1e1e1e", corner_radius=0)
        self.scroll_frame.pack(padx=10, pady=(10, 5), fill="both", expand=True)

        # Input area
        self.input_frame = ctk.CTkFrame(self, fg_color="#252525", corner_radius=8, height=50)
        self.input_frame.pack(padx=10, pady=(5, 10), fill="x")
        self.input_frame.pack_propagate(False)

        self.entry = ctk.CTkEntry(
            self.input_frame,
            placeholder_text="Escribe tus metas para este mes...",
            fg_color="transparent",
            text_color="#ffffff",
            placeholder_text_color="#666666",
            border_width=0,
            font=ctk.CTkFont(size=13),
        )
        self.entry.pack(side="left", padx=(10, 5), pady=5, fill="both", expand=True)
        self.entry.bind("<Return>", lambda e: self._send_message())

        self.send_btn = ctk.CTkButton(
            self.input_frame,
            text="Enviar",
            width=80,
            command=self._send_message,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=12, weight="bold"),
            corner_radius=6,
        )
        self.send_btn.pack(side="right", padx=(5, 10), pady=5)

        self.message_widgets: list[ctk.CTkFrame] = []

    def add_message(self, role: str, text: str) -> None:
        """Agrega una burbuja de mensaje al chat."""
        is_user = role == "user"
        bubble_color = "#00d4aa" if is_user else "#2a2a2a"
        text_color = "#000000" if is_user else "#ffffff"
        anchor = "e" if is_user else "w"

        container = ctk.CTkFrame(self.scroll_frame, fg_color="transparent")
        container.pack(pady=4, padx=10, fill="x")
        container.grid_columnconfigure(0, weight=1)

        bubble = ctk.CTkLabel(
            container,
            text=text,
            fg_color=bubble_color,
            text_color=text_color,
            font=ctk.CTkFont(size=13),
            corner_radius=12,
            wraplength=500,
            justify="left",
            padx=12,
            pady=8,
        )
        bubble.pack(anchor=anchor)

        self.message_widgets.append(container)
        self._scroll_to_bottom()

    def clear(self) -> None:
        """Limpia todos los mensajes."""
        for widget in self.message_widgets:
            widget.destroy()
        self.message_widgets.clear()

    def _send_message(self) -> None:
        text = self.entry.get().strip()
        if text:
            self.entry.delete(0, "end")
            self.on_send(text)

    def _scroll_to_bottom(self) -> None:
        self.scroll_frame._parent_canvas.yview_moveto(1.0)
