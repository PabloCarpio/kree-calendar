"""Prueba básica de importaciones y estructura del proyecto."""

import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

def test_imports():
    print("Probando importaciones...")
    try:
        from src.core.ai_client import AIClient, SYSTEM_PROMPT
        from src.core.ics_generator import generate_ics
        from src.core.profile_manager import ProfileManager
        from src.core.calendar_engine import CalendarEngine
        from src.gui.components.sidebar_menu import SidebarMenu
        from src.gui.components.chat_box import ChatBox
        from src.gui.components.calendar_grid import CalendarGrid
        from src.gui.components.radar_chart import RadarChart
        from src.gui.components.task_item import TaskItem
        from src.gui.views.onboarding_view import OnboardingView
        from src.gui.views.routine_interview_view import RoutineInterviewView
        from src.gui.views.profile_view import ProfileView
        from src.gui.views.chat_view import ChatView
        from src.gui.views.calendar_view import CalendarView
        from src.gui.views.export_preview_view import ExportPreviewView
        from src.gui.main_window import MainWindow
        print("[OK] Todas las importaciones exitosas.")
    except Exception as exc:
        print(f"[FAIL] Error en importaciones: {exc}")
        return False
    return True

def test_database():
    print("Probando base de datos...")
    try:
        from src.core.calendar_engine import CalendarEngine
        engine = CalendarEngine()
        cal_id = engine.get_or_create_calendar(2026, 5)
        assert cal_id > 0
        task_id = engine.add_task(cal_id, 15, "Tarea de prueba")
        assert task_id > 0
        tasks = engine.get_tasks(cal_id)
        assert len(tasks) >= 1
        stats = engine.get_task_stats(cal_id)
        assert "total" in stats
        print("[OK] Base de datos funcional.")
    except Exception as exc:
        print(f"[FAIL] Error en base de datos: {exc}")
        return False
    return True

def test_profile():
    print("Probando perfil...")
    try:
        from src.core.profile_manager import ProfileManager
        pm = ProfileManager()
        pm.set_user_name("Tester")
        pm.add_skill("Test Skill", "Descripción de prueba", 5, 2026)
        skills = pm.get_skills()
        assert any(s["name"] == "Test Skill" for s in skills)
        print("[OK] Perfil funcional.")
    except Exception as exc:
        print(f"[FAIL] Error en perfil: {exc}")
        return False
    return True

if __name__ == "__main__":
    results = []
    results.append(("Importaciones", test_imports()))
    results.append(("Base de datos", test_database()))
    results.append(("Perfil", test_profile()))
    print("\n--- Resultados ---")
    for name, ok in results:
        print(f"[{'OK' if ok else 'FAIL'}] {name}")
    if all(ok for _, ok in results):
        print("\nPrueba end-to-end básica completada exitosamente.")
    else:
        print("\nAlgunas pruebas fallaron.")
