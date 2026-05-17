"""Vista de perfil estilo ficha RPG con radar y habilidades."""

import customtkinter as ctk
from typing import Any

from src.gui.components.radar_chart import RadarChart


class ProfileView(ctk.CTkFrame):
    """Ficha técnica del usuario con gráfico de radar y habilidades."""

    def __init__(self, master: ctk.CTk, profile: dict[str, Any], **kwargs: any) -> None:
        super().__init__(master, corner_radius=0, **kwargs)
        self.profile = profile
        self.configure(fg_color="#1e1e1e")

        # Layout de dos columnas
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # Columna izquierda: datos del usuario
        left = ctk.CTkFrame(self, fg_color="#252525", corner_radius=12)
        left.grid(row=0, column=0, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(left, text="Ficha de Personaje", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff").pack(pady=(20, 10))

        name = profile.get("user_name", "Agente sin nombre")
        ctk.CTkLabel(left, text=f"Nombre: {name}", font=ctk.CTkFont(size=14), text_color="#cccccc").pack(anchor="w", padx=20, pady=5)

        routine = profile.get("routine", {})
        ctk.CTkLabel(left, text="Rutina", font=ctk.CTkFont(size=14, weight="bold"), text_color="#00d4aa").pack(anchor="w", padx=20, pady=(15, 5))
        ctk.CTkLabel(left, text=f"Estudios: {routine.get('studies', {}).get('description', 'N/A')}", font=ctk.CTkFont(size=12), text_color="#aaaaaa").pack(anchor="w", padx=20, pady=2)
        ctk.CTkLabel(left, text=f"Trabajo: {routine.get('work', {}).get('description', 'N/A')}", font=ctk.CTkFont(size=12), text_color="#aaaaaa").pack(anchor="w", padx=20, pady=2)
        ctk.CTkLabel(left, text=f"Metas: {routine.get('long_term_goals', 'N/A')}", font=ctk.CTkFont(size=12), text_color="#aaaaaa").pack(anchor="w", padx=20, pady=2)

        ctk.CTkLabel(left, text="Habilidades Adquiridas", font=ctk.CTkFont(size=14, weight="bold"), text_color="#00d4aa").pack(anchor="w", padx=20, pady=(15, 5))
        skills = profile.get("skills", [])
        if not skills:
            ctk.CTkLabel(left, text="Aún no has desbloqueado habilidades.", font=ctk.CTkFont(size=12), text_color="#666666").pack(anchor="w", padx=20, pady=2)
        else:
            for skill in skills:
                title = f"• {skill.get('name', 'Habilidad')} ({skill.get('month', '?')}/{skill.get('year', '?')})"
                ctk.CTkLabel(left, text=title, font=ctk.CTkFont(size=12), text_color="#cccccc").pack(anchor="w", padx=20, pady=2)
                desc = skill.get("description", "")
                if desc:
                    ctk.CTkLabel(left, text=f"  {desc}", font=ctk.CTkFont(size=11), text_color="#888888").pack(anchor="w", padx=30, pady=(0, 4))

        # Columna derecha: radar chart
        right = ctk.CTkFrame(self, fg_color="#252525", corner_radius=12)
        right.grid(row=0, column=1, padx=15, pady=15, sticky="nsew")

        ctk.CTkLabel(right, text="Estadísticas de Personaje", font=ctk.CTkFont(size=18, weight="bold"), text_color="#ffffff").pack(pady=(20, 10))
        self.radar = RadarChart(right)
        self.radar.pack(padx=10, pady=10, fill="both", expand=True)
