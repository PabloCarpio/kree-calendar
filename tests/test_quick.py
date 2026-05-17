"""Test rapido de conexion con Gemini."""

import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)


def test_simple():
    from src.core.profile_manager import ProfileManager
    from src.core.ai_client import AIClient

    pm = ProfileManager()
    api_key = pm.data.get("api_key", "")
    provider = pm.data.get("api_provider", "gemini")

    print(f"API Key: {api_key[:15]}...")
    print(f"Provider: {provider}")

    client = AIClient(api_key=api_key, provider=provider)

    print("\nValidando key...")
    try:
        valid = client.validate_key()
        print(f"Valid: {valid}")
    except Exception as e:
        print(f"Error en validacion: {e}")

    print("\nEnviando mensaje simple...")
    try:
        response = client.chat([{"role": "user", "content": "Hola, di 'Kree esta listo'"}], temperature=0.7)
        print(f"Respuesta: {response}")
    except Exception as e:
        print(f"Error en chat: {e}")


if __name__ == "__main__":
    test_simple()
