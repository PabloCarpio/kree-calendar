"""Vista de onboarding: pantalla de primer inicio con formulario de API Key."""

import customtkinter as ctk
from typing import Callable

from src.core.ai_client import AIClient


class OnboardingView(ctk.CTkFrame):
    """Pantalla de primer inicio para capturar la API Key y seleccionar proveedor."""

    def __init__(
        self,
        master: ctk.CTk,
        on_complete: Callable[[str, str, str], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.on_complete = on_complete
        self.configure(fg_color="#1e1e1e")

        container = ctk.CTkFrame(self, fg_color="#252525", corner_radius=12, width=550, height=450)
        container.place(relx=0.5, rely=0.5, anchor="center")
        container.pack_propagate(False)

        ctk.CTkLabel(
            container,
            text="Bienvenido a Kree Calendar",
            font=ctk.CTkFont(size=22, weight="bold"),
            text_color="#ffffff",
        ).pack(pady=(25, 5))

        ctk.CTkLabel(
            container,
            text="Selecciona tu proveedor de IA e ingresa tu API Key.",
            font=ctk.CTkFont(size=13),
            text_color="#aaaaaa",
        ).pack(pady=(0, 15))

        # Seleccion de proveedor
        self.provider_var = ctk.StringVar(value="gemini")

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

        # Campo URL base (solo para OpenAI-compatibles)
        self.url_frame = ctk.CTkFrame(container, fg_color="transparent")
        self.url_frame.pack(pady=5, fill="x", padx=30)
        self.url_frame.pack_forget()  # Oculto por defecto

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
        self.url_entry.insert(0, "https://api.openai.com/v1")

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

        # Info sobre Gemini
        self.gemini_info = ctk.CTkLabel(
            container,
            text="Obtén tu API Key gratis en: aistudio.google.com/app/apikey",
            font=ctk.CTkFont(size=11),
            text_color="#00d4aa",
        )
        self.gemini_info.pack(pady=2)

        self.error_lbl = ctk.CTkLabel(
            container,
            text="",
            font=ctk.CTkFont(size=12),
            text_color="#ff5555",
        )
        self.error_lbl.pack(pady=(5, 5))

        self.btn = ctk.CTkButton(
            container,
            text="Continuar",
            width=200,
            height=40,
            command=self._validate,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=8,
        )
        self.btn.pack(pady=10)

    def _on_provider_change(self) -> None:
        """Muestra u oculta el campo de URL base segun el proveedor."""
        if self.provider_var.get() == "openai":
            self.url_frame.pack(pady=5, fill="x", padx=30, before=self.error_lbl)
            self.gemini_info.pack_forget()
        else:
            self.url_frame.pack_forget()
            self.gemini_info.pack(pady=2)

    def _validate(self) -> None:
        key = self.entry.get().strip()
        if not key:
            self.error_lbl.configure(text="La API Key es obligatoria.")
            return

        provider = self.provider_var.get()
        base_url = ""
        if provider == "openai":
            base_url = self.url_entry.get().strip()
            if not base_url:
                self.error_lbl.configure(text="La URL base es obligatoria para este proveedor.")
                return

        self.btn.configure(state="disabled", text="Validando...")
        self.update_idletasks()

        try:
            client = AIClient(api_key=key, provider=provider, base_url=base_url or None)
            if client.validate_key():
                self.on_complete(key, provider, base_url)
            else:
                self.error_lbl.configure(text="API Key invalida. Intenta de nuevo.")
                self.btn.configure(state="normal", text="Continuar")
        except Exception as exc:
            self.error_lbl.configure(text=f"Error de validacion: {exc}")
            self.btn.configure(state="normal", text="Continuar")
