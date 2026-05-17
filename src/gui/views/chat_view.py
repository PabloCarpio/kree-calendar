"""Vista central de chat con logo de lobo e integración con IA."""

import os
from typing import Callable

import customtkinter as ctk
from PIL import Image

from src.gui.components.chat_box import ChatBox


class ChatView(ctk.CTkFrame):
    """Vista de chat de planificación mensual."""

    def __init__(
        self,
        master: ctk.CTk,
        on_send_message: Callable[[str], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.on_send_message = on_send_message
        self.configure(fg_color="#1e1e1e")

        # Logo de lobo
        logo_path = os.path.join(os.path.dirname(__file__), "..", "..", "..", "assets", "wolf_logo.png")
        if os.path.exists(logo_path):
            img = Image.open(logo_path)
            img = img.resize((80, 80), Image.Resampling.LANCZOS)
            self.logo_img = ctk.CTkImage(light_image=img, dark_image=img, size=(80, 80))
            self.logo_lbl = ctk.CTkLabel(self, image=self.logo_img, text="")
        else:
            self.logo_lbl = ctk.CTkLabel(self, text="🐺", font=ctk.CTkFont(size=40))
        self.logo_lbl.pack(pady=(20, 5))

        ctk.CTkLabel(
            self,
            text="Kree Coach",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#00d4aa",
        ).pack(pady=(0, 10))

        self.chat_box = ChatBox(self, on_send=self.on_send_message)
        self.chat_box.pack(padx=15, pady=10, fill="both", expand=True)

    def add_message(self, role: str, text: str) -> None:
        self.chat_box.add_message(role, text)

    def clear_chat(self) -> None:
        self.chat_box.clear()

    def show_typing_indicator(self, text: str = "Kree esta organizando tu mes...") -> None:
        """Muestra un indicador de que la IA esta procesando."""
        self.typing_lbl = ctk.CTkLabel(
            self,
            text=text,
            font=ctk.CTkFont(size=12, slant="italic"),
            text_color="#888888",
        )
        self.typing_lbl.pack(pady=5)
        self.update_idletasks()

    def hide_typing_indicator(self) -> None:
        """Oculta el indicador de procesamiento."""
        if hasattr(self, "typing_lbl") and self.typing_lbl:
            self.typing_lbl.destroy()
            self.typing_lbl = None
