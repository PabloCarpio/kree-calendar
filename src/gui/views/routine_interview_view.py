"""Vista de entrevista de rutina estructurada."""

import customtkinter as ctk
from typing import Callable, Any


class RoutineInterviewView(ctk.CTkFrame):
    """Formulario estructurado para capturar la rutina del usuario."""

    def __init__(
        self,
        master: ctk.CTk,
        on_complete: Callable[[dict[str, Any]], None],
        **kwargs: any,
    ) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.on_complete = on_complete
        self.configure(fg_color="#1e1e1e")

        # Scrollable frame para el formulario
        self.scroll = ctk.CTkScrollableFrame(self, fg_color="#1e1e1e", corner_radius=0)
        self.scroll.pack(fill="both", expand=True, padx=20, pady=20)

        ctk.CTkLabel(
            self.scroll,
            text="Configura tu Rutina",
            font=ctk.CTkFont(size=20, weight="bold"),
            text_color="#ffffff",
        ).pack(pady=(0, 20))

        self.fields: dict[str, ctk.CTkEntry] = {}

        sections = [
            ("Nombre", [("user_name", "¿Cómo quieres que te llame Kree?")]),
            ("Estudios", [
                ("studies_desc", "¿Qué estudias?"),
                ("studies_sched", "Horario de estudios (ej. Lunes a Viernes 8:00-14:00)"),
            ]),
            ("Trabajo", [
                ("work_desc", "¿En qué trabajas?"),
                ("work_sched", "Horario de trabajo"),
            ]),
            ("Metas", [
                ("long_term_goals", "Metas a largo plazo"),
                ("monthly_goals", "¿Qué te propones lograr este mes?"),
            ]),
            ("Descanso", [
                ("bedtime", "Hora de dormir"),
                ("wake_time", "Hora de despertar"),
                ("breakfast", "Desayuno"),
                ("lunch", "Almuerzo"),
                ("dinner", "Cena"),
                ("rest_time", "Tiempo de descanso obligatorio"),
            ]),
        ]

        for section_title, fields in sections:
            ctk.CTkLabel(
                self.scroll,
                text=section_title,
                font=ctk.CTkFont(size=14, weight="bold"),
                text_color="#00d4aa",
            ).pack(anchor="w", pady=(15, 5))
            for key, placeholder in fields:
                entry = ctk.CTkEntry(
                    self.scroll,
                    placeholder_text=placeholder,
                    width=500,
                    height=35,
                    fg_color="#252525",
                    text_color="#ffffff",
                    placeholder_text_color="#666666",
                    border_color="#444444",
                    font=ctk.CTkFont(size=12),
                )
                entry.pack(pady=4, anchor="w")
                self.fields[key] = entry

        self.error_lbl = ctk.CTkLabel(self.scroll, text="", font=ctk.CTkFont(size=12), text_color="#ff5555")
        self.error_lbl.pack(pady=10)

        ctk.CTkButton(
            self.scroll,
            text="Guardar y Continuar",
            width=200,
            height=40,
            command=self._save,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=14, weight="bold"),
            corner_radius=8,
        ).pack(pady=20)

    def _save(self) -> None:
        missing = [k for k, e in self.fields.items() if not e.get().strip()]
        if missing:
            self.error_lbl.configure(text="Completa todos los campos obligatorios (*).")
            return

        routine = {
            "studies": {
                "description": self.fields["studies_desc"].get().strip(),
                "schedule": self.fields["studies_sched"].get().strip(),
            },
            "work": {
                "description": self.fields["work_desc"].get().strip(),
                "schedule": self.fields["work_sched"].get().strip(),
            },
            "long_term_goals": self.fields["long_term_goals"].get().strip(),
            "monthly_goals": self.fields["monthly_goals"].get().strip(),
            "sleep": {
                "bedtime": self.fields["bedtime"].get().strip(),
                "wake_time": self.fields["wake_time"].get().strip(),
            },
            "meals": {
                "breakfast": self.fields["breakfast"].get().strip(),
                "lunch": self.fields["lunch"].get().strip(),
                "dinner": self.fields["dinner"].get().strip(),
            },
            "rest_time": self.fields["rest_time"].get().strip(),
        }
        user_name = self.fields["user_name"].get().strip()
        self.on_complete({"user_name": user_name, "routine": routine})
