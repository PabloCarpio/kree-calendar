"""Vista de configuracion del proveedor de IA."""

import customtkinter as ctk
from typing import Callable

from src.core.ai_client import AIClient


class AISettingsView(ctk.CTkFrame):
    """Pantalla para cambiar el proveedor de IA y la API key."""

    def __init__(
        self,
        master: ctk.CTk,
        current_provider: str,
        current_key: str,
        current_base_url: str,
        on_save: Callable[[str, str, str], None],
        on_cancel: Callable[[], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.on_save = on_save
        self.on_cancel = on_cancel
        self.configure(fg_color="#1e1e1e")

        container = ctk.CTkFrame(self, fg_color="#252525", corner_radius=12, width=550, height=500)
        container.place(relx=0.5, rely=0.5, anchor="center")
        container.pack_propagate(False)

        ctk.CTkLabel(
            container,
            text="Configuracion de IA",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#ffffff",
        ).pack(pady=(25, 10))

        ctk.CTkLabel(
            container,
            text="Cambia tu proveedor de IA o API key.",
            font=ctk.CTkFont(size=12),
            text_color="#aaaaaa",
        ).pack(pady=(0, 15))

        # Seleccion de proveedor
        self.provider_var = ctk.StringVar(value=current_provider)

        provider_frame = ctk.CTkFrame(container, fg_color="transparent")
        provider_frame.pack(pady=5)

        ctk.CTkRadioButton(
            provider_frame,
            text="Google Gemini (gratis)",
            variable=self.provider_var,
            value="gemini",
            command=self._on_provider_change,
            fg_color="#00d4aa",
            text_color="#ffffff",
            font=ctk.CTkFont(size=12),
        ).pack(side="left", padx=10)

        ctk.CTkRadioButton(
            provider_frame,
            text="Otro (OpenAI, OpenRouter, etc.)",
            variable=self.provider_var,
            value="openai",
            command=self._on_provider_change,
            fg_color="#00d4aa",
            text_color="#ffffff",
            font=ctk.CTkFont(size=12),
        ).pack(side="left", padx=10)

        # Campo URL base
        self.url_frame = ctk.CTkFrame(container, fg_color="transparent")
        self.url_frame.pack(pady=5, fill="x", padx=30)
        if current_provider != "openai":
            self.url_frame.pack_forget()

        ctk.CTkLabel(self.url_frame, text="URL Base:", font=ctk.CTkFont(size=12), text_color="#cccccc").pack(anchor="w")
        self.url_entry = ctk.CTkEntry(
            self.url_frame,
            placeholder_text="https://api.openai.com/v1",
            width=480,
            height=35,
            fg_color="#1e1e1e",
            text_color="#ffffff",
            placeholder_text_color="#666666",
            border_color="#444444",
            font=ctk.CTkFont(size=12),
        )
        self.url_entry.pack(pady=2)
        self.url_entry.insert(0, current_base_url or "https://api.openai.com/v1")

        # Campo API Key
        ctk.CTkLabel(container, text="API Key:", font=ctk.CTkFont(size=12), text_color="#cccccc").pack(anchor="w", padx=30, pady=(10, 0))
        self.entry = ctk.CTkEntry(
            container,
            placeholder_text="Ingresa tu API Key...",
            width=480,
            height=35,
            fg_color="#1e1e1e",
            text_color="#ffffff",
            placeholder_text_color="#666666",
            border_color="#444444",
            font=ctk.CTkFont(size=12),
        )
        self.entry.pack(pady=2)
        self.entry.insert(0, current_key)

        # Info
        self.gemini_info = ctk.CTkLabel(
            container,
            text="Obtén tu API Key gratis en: aistudio.google.com/app/apikey",
            font=ctk.CTkFont(size=11),
            text_color="#00d4aa",
        )
        self.gemini_info.pack(pady=2)

        if current_provider == "openai":
            self.gemini_info.pack_forget()

        # Mensaje de error 429
        self.error_frame = ctk.CTkFrame(container, fg_color="#331111", corner_radius=8)
        self.error_frame.pack(pady=10, fill="x", padx=30)
        ctk.CTkLabel(
            self.error_frame,
            text="Si ves error 429 con Gemini:\n"
                 "1. Espera 1 minuto entre mensajes\n"
                 "2. Obtén una nueva API key si la cuota diaria se agotó\n"
                 "3. Considera usar OpenRouter como alternativa",
            font=ctk.CTkFont(size=11),
            text_color="#ff8888",
            justify="left",
        ).pack(padx=10, pady=10)

        self.error_lbl = ctk.CTkLabel(
            container,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="#ff5555",
        )
        self.error_lbl.pack(pady=5)

        # Botones
        btn_frame = ctk.CTkFrame(container, fg_color="transparent")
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
            text="Guardar y Probar",
            width=180,
            command=self._save,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=8,
        ).pack(side="left", padx=10)

    def _on_provider_change(self) -> None:
        if self.provider_var.get() == "openai":
            self.url_frame.pack(pady=5, fill="x", padx=30, before=self.gemini_info)
            self.gemini_info.pack_forget()
        else:
            self.url_frame.pack_forget()
            self.gemini_info.pack(pady=2)

    def _save(self) -> None:
        key = self.entry.get().strip()
        if not key:
            self.error_lbl.configure(text="La API Key es obligatoria.")
            return

        provider = self.provider_var.get()
        base_url = ""
        if provider == "openai":
            base_url = self.url_entry.get().strip()
            if not base_url:
                self.error_lbl.configure(text="La URL base es obligatoria.")
                return

        self.error_lbl.configure(text="Validando...")
        self.update_idletasks()

        try:
            client = AIClient(api_key=key, provider=provider, base_url=base_url or None)
            if client.validate_key():
                self.on_save(key, provider, base_url)
            else:
                self.error_lbl.configure(text="API Key invalida. Intenta de nuevo.")
        except Exception as exc:
            error_str = str(exc)
            if "429" in error_str or "quota" in error_str.lower():
                self.error_lbl.configure(text="Cuota agotada. Intenta con otra API key o espera unos minutos.")
            else:
                self.error_lbl.configure(text=f"Error: {exc}")
