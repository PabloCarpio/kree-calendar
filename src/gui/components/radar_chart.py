"""Gráfico de radar estático de 8 ejes embebido en CustomTkinter."""

import customtkinter as ctk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np


class RadarChart(ctk.CTkFrame):
    """Gráfico de radar de 8 ejes para perfil de usuario."""

    AXES = [
        "Disciplina",
        "Mentalidad de\nCrecimiento",
        "Inteligencia\nSocial",
        "Control\nEmocional",
        "Ambición /\nVisión",
        "Responsabilidad\nFinanciera",
        "Salud y\nEnergía",
        "Integridad",
    ]

    def __init__(self, master: ctk.CTk, values: list[float] | None = None, **kwargs: any) -> None:
        super().__init__(master, corner_radius=12, **kwargs)
        self.configure(fg_color="#1e1e1e")

        self.values = values if values else [6, 7, 5, 8, 7, 6, 5, 9]
        self._build_chart()

    def _build_chart(self) -> None:
        num_vars = len(self.AXES)
        angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
        # Cerrar el polígono
        self.values += self.values[:1]
        angles += angles[:1]

        fig = Figure(figsize=(5, 5), facecolor="#1e1e1e")
        ax = fig.add_subplot(111, polar=True)
        ax.set_facecolor("#1e1e1e")

        ax.plot(angles, self.values, color="#00d4aa", linewidth=2)
        ax.fill(angles, self.values, color="#00d4aa", alpha=0.25)

        ax.set_xticks(angles[:-1])
        ax.set_xticklabels(self.AXES, color="#ffffff", size=8)
        ax.set_yticks([2, 4, 6, 8, 10])
        ax.set_yticklabels(["2", "4", "6", "8", "10"], color="#888888", size=7)
        ax.tick_params(colors="#ffffff")
        ax.spines["polar"].set_color("#444444")
        ax.grid(color="#444444", linestyle="--", linewidth=0.5)

        canvas = FigureCanvasTkAgg(fig, master=self)
        canvas.draw()
        canvas.get_tk_widget().pack(padx=10, pady=10, fill="both", expand=True)
