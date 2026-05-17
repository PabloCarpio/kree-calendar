"""Gestor de perfil de usuario en JSON."""

import json
import os
from datetime import datetime
from typing import Any

PROFILE_PATH = os.path.join(os.path.dirname(__file__), "..", "..", "data", "profile.json")


class ProfileManager:
    """CRUD de perfil de usuario almacenado en JSON."""

    def __init__(self, path: str = PROFILE_PATH) -> None:
        self.path = path
        self._data: dict[str, Any] = {}
        self.load()

    def load(self) -> dict[str, Any]:
        """Carga el perfil desde disco."""
        if not os.path.exists(self.path):
            self._data = self._default_profile()
            self.save()
        else:
            with open(self.path, "r", encoding="utf-8") as f:
                self._data = json.load(f)
        return self._data

    def save(self) -> None:
        """Persiste el perfil en disco."""
        self._data["updated_at"] = datetime.now().isoformat()
        with open(self.path, "w", encoding="utf-8") as f:
            json.dump(self._data, f, indent=2, ensure_ascii=False)

    @property
    def data(self) -> dict[str, Any]:
        return self._data

    def is_onboarded(self) -> bool:
        """Retorna True si el perfil tiene API Key y rutina configurada."""
        return bool(
            self._data.get("api_key")
            and self._data.get("api_provider")
            and self._data.get("routine", {}).get("sleep", {}).get("bedtime")
        )

    def set_api_key(self, key: str) -> None:
        self._data["api_key"] = key
        self.save()

    def set_api_provider(self, provider: str) -> None:
        self._data["api_provider"] = provider
        self.save()

    def set_api_base_url(self, base_url: str) -> None:
        self._data["api_base_url"] = base_url
        self.save()

    def set_user_name(self, name: str) -> None:
        self._data["user_name"] = name
        self.save()

    def set_routine(self, routine: dict[str, Any]) -> None:
        self._data["routine"] = routine
        self.save()

    def add_skill(self, name: str, description: str, month: int, year: int) -> None:
        skill = {
            "name": name,
            "description": description,
            "month": month,
            "year": year,
            "timestamp": datetime.now().isoformat(),
        }
        if "skills" not in self._data:
            self._data["skills"] = []
        self._data["skills"].append(skill)
        self.save()

    def get_skills(self) -> list[dict[str, Any]]:
        return self._data.get("skills", [])

    @staticmethod
    def _default_profile() -> dict[str, Any]:
        return {
            "api_key": "",
            "api_provider": "gemini",
            "api_base_url": "",
            "user_name": "",
            "routine": {
                "studies": {"description": "", "schedule": ""},
                "work": {"description": "", "schedule": ""},
                "long_term_goals": "",
                "monthly_goals": "",
                "sleep": {"bedtime": "", "wake_time": ""},
                "meals": {"breakfast": "", "lunch": "", "dinner": ""},
                "rest_time": "",
            },
            "skills": [],
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
        }
