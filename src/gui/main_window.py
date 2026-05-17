"""Ventana principal y controlador de navegación de Kree Calendar."""

import os
from datetime import datetime
from typing import Any

import customtkinter as ctk

from src.core.profile_manager import ProfileManager
from src.core.calendar_engine import CalendarEngine
from src.core.ai_client import AIClient
from src.core.ics_generator import generate_ics
from src.gui.components.sidebar_menu import SidebarMenu
from src.gui.views.chat_view import ChatView
from src.gui.views.calendar_view import CalendarView
from src.gui.views.profile_view import ProfileView
from src.gui.views.onboarding_view import OnboardingView
from src.gui.views.routine_interview_view import RoutineInterviewView
from src.gui.views.export_preview_view import ExportPreviewView
from src.gui.views.ai_settings_view import AISettingsView
from src.gui.views.calendar_preview_view import CalendarPreviewView
from src.core.ai_client import is_finish_request, parse_proposals


class MainWindow(ctk.CTk):
    """Ventana principal con sidebar y área central de vistas."""

    def __init__(self) -> None:
        super().__init__()
        self.title("Kree Calendar")
        self.geometry("1280x800")
        self.minsize(1280, 720)
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")
        self.configure(fg_color="#1e1e1e")

        self.profile_manager = ProfileManager()
        self.calendar_engine = CalendarEngine()
        self.ai_client: AIClient | None = None
        self.current_year = datetime.now().year
        self.current_month = datetime.now().month
        self.current_view_name = ""
        self.views: dict[str, ctk.CTkFrame] = {}

        self._build_layout()
        self._check_onboarding()

        self.bind("<Control-Return>", lambda e: self._show_chat())
        self.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_layout(self) -> None:
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        self.sidebar = SidebarMenu(
            self,
            on_select_month=self._on_month_selected,
            on_continue_planning=self._show_chat,
            on_profile=self._show_profile,
            on_ai_settings=self._show_ai_settings,
        )
        self.sidebar.grid(row=0, column=0, sticky="ns")

        self.content_frame = ctk.CTkFrame(self, fg_color="#1e1e1e", corner_radius=0)
        self.content_frame.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        self.content_frame.grid_columnconfigure(0, weight=1)
        self.content_frame.grid_rowconfigure(0, weight=1)

    def _check_onboarding(self) -> None:
        if not self.profile_manager.is_onboarded():
            self._show_onboarding()
        else:
            p = self.profile_manager.data
            self.ai_client = AIClient(
                api_key=p.get("api_key", ""),
                provider=p.get("api_provider", "gemini"),
                base_url=p.get("api_base_url") or None,
            )
            self._show_chat()

    def _clear_content(self) -> None:
        for widget in self.content_frame.winfo_children():
            widget.destroy()
        self.views.clear()

    def _show_onboarding(self) -> None:
        self._clear_content()
        view = OnboardingView(self.content_frame, on_complete=self._onboarding_key_done)
        view.pack(fill="both", expand=True)
        self.current_view_name = "onboarding"

    def _onboarding_key_done(self, key: str, provider: str, base_url: str) -> None:
        self.profile_manager.set_api_key(key)
        self.profile_manager.set_api_provider(provider)
        if base_url:
            self.profile_manager.set_api_base_url(base_url)
        self._clear_content()
        view = RoutineInterviewView(self.content_frame, on_complete=self._onboarding_routine_done)
        view.pack(fill="both", expand=True)
        self.current_view_name = "routine"

    def _onboarding_routine_done(self, data: dict[str, Any]) -> None:
        self.profile_manager.set_user_name(data["user_name"])
        self.profile_manager.set_routine(data["routine"])
        p = self.profile_manager.data
        self.ai_client = AIClient(
            api_key=p.get("api_key", ""),
            provider=p.get("api_provider", "gemini"),
            base_url=p.get("api_base_url") or None,
        )
        self._show_chat()

    def _show_chat(self) -> None:
        self._clear_content()
        self.sidebar.set_active_month(self.current_month)
        view = ChatView(self.content_frame, on_send_message=self._handle_chat_send)
        view.pack(fill="both", expand=True)
        self.views["chat"] = view
        self.current_view_name = "chat"

        # Cargar historial
        history = self.calendar_engine.get_chat_history(self.current_year, self.current_month)
        for msg in history:
            view.add_message(msg["role"], msg["content"])

    def _handle_chat_send(self, text: str) -> None:
        view = self.views.get("chat")
        if not view or not self.ai_client:
            return

        view.add_message("user", text)
        self.calendar_engine.add_chat_message(self.current_year, self.current_month, "user", text)

        # Detectar si el usuario quiere generar propuestas
        if is_finish_request(text):
            self._generate_proposals(view, text)
            return

        # Construir contexto con perfil
        profile_text = self._build_profile_context()
        messages = [
            {"role": "system", "content": f"Contexto del usuario:\n{profile_text}"},
            {"role": "user", "content": text},
        ]

        try:
            response = self.ai_client.chat(messages)
            view.add_message("assistant", response)
            self.calendar_engine.add_chat_message(self.current_year, self.current_month, "assistant", response)
        except Exception as exc:
            error_str = str(exc)
            if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str or "quota" in error_str.lower():
                error_msg = (
                    "[Limite de cuota alcanzado]\n\n"
                    "Has alcanzado el limite gratuito de requests de Gemini. "
                    "Esto ocurre cuando:\n"
                    "- Se hacen demasiadas peticiones por minuto (maximo 1 cada 2 segundos)\n"
                    "- Se agoto la cuota diaria del tier gratuito\n\n"
                    "**Soluciones:**\n"
                    "1. Espera unos minutos y vuelve a intentar\n"
                    "2. Obtén una nueva API key en aistudio.google.com/app/apikey\n"
                    "3. Considera actualizar a un plan de pago de Google AI Studio"
                )
            else:
                error_msg = f"[Error] No pude conectar con la IA: {exc}"
            view.add_message("assistant", error_msg)

    def _generate_proposals(self, view: ChatView, text: str) -> None:
        """Genera las propuestas A y B tras la negociacion."""
        view.show_typing_indicator("Kree esta organizando tu mes...")
        self.update_idletasks()

        # Construir contexto completo
        profile_text = self._build_profile_context()
        # Obtener historial reciente del chat
        history = self.calendar_engine.get_chat_history(self.current_year, self.current_month)
        chat_context = "\n".join([f"{msg['role']}: {msg['content']}" for msg in history[-10:]])

        prompt = (
            f"Basado en la siguiente conversacion y el perfil del usuario, genera DOS propuestas de calendario "
            f"para el mes {self.current_month} del año {self.current_year}.\n\n"
            f"Perfil del usuario:\n{profile_text}\n\n"
            f"Conversacion reciente:\n{chat_context}\n\n"
            f"El usuario dijo: '{text}'\n\n"
            f"Recuerda: genera Propuesta A (plan fiel) y Propuesta B (plan optimizado) en formato JSON valido."
        )

        messages = [
            {"role": "system", "content": f"Contexto del usuario:\n{profile_text}"},
            {"role": "user", "content": prompt},
        ]

        try:
            response = self.ai_client.chat(messages, temperature=0.7)
            view.hide_typing_indicator()

            # Guardar respuesta en historial
            self.calendar_engine.add_chat_message(self.current_year, self.current_month, "assistant", response)

            # Intentar parsear propuestas
            proposals = parse_proposals(response)

            if proposals:
                # Guardar propuestas temporalmente
                self._pending_proposals = proposals
                # Mostrar previsualizacion
                self._show_preview(proposals)
            else:
                # No se encontraron propuestas, mostrar respuesta como chat normal
                view.add_message("assistant", response)
        except Exception as exc:
            view.hide_typing_indicator()
            view.add_message("assistant", f"[Error] No pude generar las propuestas: {exc}")

    def _show_preview(self, proposals: dict[str, Any]) -> None:
        """Muestra la vista de previsualizacion con las dos propuestas."""
        self._clear_content()

        view = CalendarPreviewView(
            self.content_frame,
            year=self.current_year,
            month=self.current_month,
            proposal_a=proposals["proposal_a"],
            proposal_b=proposals["proposal_b"],
            on_accept_a=self._accept_proposal_a,
            on_accept_b=self._accept_proposal_b,
            on_cancel=self._cancel_preview,
        )
        view.pack(fill="both", expand=True)
        self.views["preview"] = view
        self.current_view_name = "preview"

    def _accept_proposal_a(self) -> None:
        """Guarda la Propuesta A en la base de datos."""
        self._save_proposal_tasks("proposal_a")

    def _accept_proposal_b(self) -> None:
        """Guarda la Propuesta B en la base de datos."""
        self._save_proposal_tasks("proposal_b")

    def _save_proposal_tasks(self, proposal_key: str) -> None:
        """Guarda las tareas de una propuesta en SQLite."""
        if not hasattr(self, "_pending_proposals") or not self._pending_proposals:
            return

        proposals = self._pending_proposals
        tasks = proposals.get(proposal_key, {}).get("tasks", [])

        cal_id = self.calendar_engine.get_or_create_calendar(self.current_year, self.current_month)
        saved_count = 0

        for task in tasks:
            try:
                self.calendar_engine.add_task(
                    calendar_id=cal_id,
                    day=task["day"],
                    title=task["title"],
                    description=task.get("description", ""),
                )
                saved_count += 1
            except Exception:
                pass

        # Dialogo de confirmacion
        dialog = ctk.CTkToplevel(self)
        dialog.title("Propuesta Guardada")
        dialog.geometry("400x180")
        dialog.configure(fg_color="#1e1e1e")
        dialog.transient(self)
        dialog.grab_set()

        ctk.CTkLabel(
            dialog,
            text="¡Calendario guardado!",
            font=ctk.CTkFont(size=16, weight="bold"),
            text_color="#00d4aa",
        ).pack(pady=(20, 10))

        ctk.CTkLabel(
            dialog,
            text=f"Se guardaron {saved_count} tareas en {self._month_name(self.current_month)}.",
            font=ctk.CTkFont(size=12),
            text_color="#cccccc",
        ).pack(pady=5)

        def on_close():
            dialog.destroy()
            self._pending_proposals = None
            self._show_calendar()

        ctk.CTkButton(
            dialog,
            text="Ver Calendario",
            command=on_close,
            fg_color="#00d4aa",
            hover_color="#00b894",
            text_color="#000000",
            font=ctk.CTkFont(size=13, weight="bold"),
            corner_radius=8,
        ).pack(pady=15)

    def _cancel_preview(self) -> None:
        """Cancela la previsualizacion y vuelve al chat."""
        self._pending_proposals = None
        self._show_chat()

    @staticmethod
    def _month_name(month: int) -> str:
        names = [
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre",
        ]
        return names[month - 1]

    def _build_profile_context(self) -> str:
        p = self.profile_manager.data
        r = p.get("routine", {})
        return (
            f"Nombre: {p.get('user_name')}\n"
            f"Estudios: {r.get('studies', {}).get('description')} ({r.get('studies', {}).get('schedule')})\n"
            f"Trabajo: {r.get('work', {}).get('description')} ({r.get('work', {}).get('schedule')})\n"
            f"Metas largo plazo: {r.get('long_term_goals')}\n"
            f"Metas mes: {r.get('monthly_goals')}\n"
            f"Sueño: {r.get('sleep', {}).get('bedtime')} - {r.get('sleep', {}).get('wake_time')}\n"
            f"Comidas: {r.get('meals', {}).get('breakfast')}, {r.get('meals', {}).get('lunch')}, {r.get('meals', {}).get('dinner')}\n"
            f"Descanso: {r.get('rest_time')}"
        )

    def _on_month_selected(self, month: int) -> None:
        self.current_month = month
        self._show_calendar()

    def _show_calendar(self) -> None:
        self._clear_content()
        cal_id = self.calendar_engine.get_or_create_calendar(self.current_year, self.current_month)
        tasks = self.calendar_engine.get_tasks(cal_id)
        weekly_goals = self.calendar_engine.get_weekly_goals(cal_id)

        view = CalendarView(
            self.content_frame,
            year=self.current_year,
            month=self.current_month,
            tasks=tasks,
            weekly_goals=weekly_goals,
            on_edit_task=self._edit_task,
            on_move_task=self._move_task,
            on_export=self._show_export_preview,
        )
        view.pack(fill="both", expand=True)
        self.views["calendar"] = view
        self.current_view_name = "calendar"

    def _edit_task(self, task: dict[str, Any]) -> None:
        # Modal simple para editar tarea
        dialog = ctk.CTkToplevel(self)
        dialog.title("Editar Tarea")
        dialog.geometry("400x200")
        dialog.configure(fg_color="#1e1e1e")

        ctk.CTkLabel(dialog, text="Título:", text_color="#ffffff").pack(pady=(15, 5))
        entry = ctk.CTkEntry(dialog, width=350, fg_color="#252525", text_color="#ffffff")
        entry.insert(0, task.get("title", ""))
        entry.pack(pady=5)

        def save():
            new_title = entry.get().strip()
            if new_title:
                self.calendar_engine.update_task(task["id"], title=new_title)
                dialog.destroy()
                self._show_calendar()

        ctk.CTkButton(dialog, text="Guardar", command=save, fg_color="#00d4aa", text_color="#000000").pack(pady=15)

    def _move_task(self, task: dict[str, Any]) -> None:
        dialog = ctk.CTkToplevel(self)
        dialog.title("Mover Tarea")
        dialog.geometry("300x150")
        dialog.configure(fg_color="#1e1e1e")

        ctk.CTkLabel(dialog, text="Nuevo día del mes:", text_color="#ffffff").pack(pady=(15, 5))
        day_entry = ctk.CTkEntry(dialog, width=200, fg_color="#252525", text_color="#ffffff")
        day_entry.pack(pady=5)

        def save():
            try:
                new_day = int(day_entry.get().strip())
                if 1 <= new_day <= 31:
                    self.calendar_engine.update_task(task["id"], day=new_day)
                    dialog.destroy()
                    self._show_calendar()
            except ValueError:
                pass

        ctk.CTkButton(dialog, text="Mover", command=save, fg_color="#00d4aa", text_color="#000000").pack(pady=10)

    def _show_export_preview(self) -> None:
        cal_id = self.calendar_engine.get_or_create_calendar(self.current_year, self.current_month)
        tasks = self.calendar_engine.get_tasks(cal_id)
        if not tasks:
            return

        self._clear_content()
        view = ExportPreviewView(
            self.content_frame,
            tasks=tasks,
            on_confirm=lambda: self._do_export(tasks),
            on_cancel=self._show_calendar,
        )
        view.pack(fill="both", expand=True)
        self.current_view_name = "export"

    def _do_export(self, tasks: list[dict[str, Any]]) -> None:
        try:
            filepath = generate_ics(tasks, self.current_year, self.current_month)
            # Notificación
            dialog = ctk.CTkToplevel(self)
            dialog.title("Exportación Exitosa")
            dialog.geometry("500x200")
            dialog.configure(fg_color="#1e1e1e")
            ctk.CTkLabel(dialog, text="¡Calendario exportado!", font=ctk.CTkFont(size=16, weight="bold"), text_color="#00d4aa").pack(pady=(20, 10))
            ctk.CTkLabel(dialog, text=f"Archivo: {filepath}", font=ctk.CTkFont(size=12), text_color="#cccccc").pack(pady=5)
            ctk.CTkLabel(dialog, text="Importa el archivo .ics en Google Calendar.", font=ctk.CTkFont(size=12), text_color="#888888").pack(pady=5)
            ctk.CTkButton(dialog, text="Cerrar", command=dialog.destroy, fg_color="#00d4aa", text_color="#000000").pack(pady=15)

            # Limpiar chat del mes
            self.calendar_engine.clear_chat_history(self.current_year, self.current_month)

            # Detectar mes completado para gamificación
            cal_id = self.calendar_engine.get_or_create_calendar(self.current_year, self.current_month)
            if self.calendar_engine.is_month_fully_completed(cal_id):
                self._trigger_skill_generation(cal_id)
        except Exception as exc:
            dialog = ctk.CTkToplevel(self)
            dialog.title("Error")
            dialog.geometry("400x120")
            dialog.configure(fg_color="#1e1e1e")
            ctk.CTkLabel(dialog, text=f"Error al exportar: {exc}", text_color="#ff5555").pack(pady=20)
            ctk.CTkButton(dialog, text="Cerrar", command=dialog.destroy).pack(pady=10)

    def _trigger_skill_generation(self, calendar_id: int) -> None:
        if not self.ai_client:
            return
        tasks = self.calendar_engine.get_tasks(calendar_id)
        summary = "\n".join([f"- {t.get('title', '')}" for t in tasks if t.get("completed")])
        try:
            badge = self.ai_client.generate_skill_badge(summary)
            self.profile_manager.add_skill(badge["name"], badge["description"], self.current_month, self.current_year)
        except Exception:
            pass

    def _show_ai_settings(self) -> None:
        self._clear_content()
        p = self.profile_manager.data
        view = AISettingsView(
            self.content_frame,
            current_provider=p.get("api_provider", "gemini"),
            current_key=p.get("api_key", ""),
            current_base_url=p.get("api_base_url", ""),
            on_save=self._save_ai_settings,
            on_cancel=self._show_chat,
        )
        view.pack(fill="both", expand=True)
        self.current_view_name = "ai_settings"

    def _save_ai_settings(self, key: str, provider: str, base_url: str) -> None:
        self.profile_manager.set_api_key(key)
        self.profile_manager.set_api_provider(provider)
        if base_url:
            self.profile_manager.set_api_base_url(base_url)
        # Re-crear el cliente de IA con la nueva configuracion
        p = self.profile_manager.data
        self.ai_client = AIClient(
            api_key=p.get("api_key", ""),
            provider=p.get("api_provider", "gemini"),
            base_url=p.get("api_base_url") or None,
        )
        self._show_chat()

    def _show_profile(self) -> None:
        self._clear_content()
        view = ProfileView(self.content_frame, profile=self.profile_manager.data)
        view.pack(fill="both", expand=True)
        self.views["profile"] = view
        self.current_view_name = "profile"

    def _on_close(self) -> None:
        self.destroy()


if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()
