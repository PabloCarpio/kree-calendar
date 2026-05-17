"""Test rapido de conexion con OpenRouter."""

import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)


def test_openrouter():
    from src.core.profile_manager import ProfileManager
    from src.core.ai_client import AIClient

    pm = ProfileManager()
    api_key = pm.data.get("api_key", "")
    provider = pm.data.get("api_provider", "openai")
    base_url = pm.data.get("api_base_url", "")

    print(f"API Key: {api_key[:20]}...")
    print(f"Provider: {provider}")
    print(f"Base URL: {base_url}")
    print()

    client = AIClient(api_key=api_key, provider=provider, base_url=base_url or None)

    print("1. Validando API key...")
    try:
        valid = client.validate_key()
        print(f"   Resultado: {'VALIDA' if valid else 'INVALIDA'}")
    except Exception as e:
        print(f"   Error: {e}")
        return False

    print("\n2. Enviando mensaje de prueba...")
    try:
        messages = [
            {"role": "user", "content": "Hola Kree, soy Pablo. Este mes quiero aprender Python y hacer ejercicio. Dame una breve respuesta de prueba."}
        ]
        response = client.chat(messages, temperature=0.7)
        print(f"   [OK] Respuesta recibida!")
        print(f"   \n   Respuesta:\n   {response[:300]}...")
        return True
    except Exception as e:
        print(f"   [ERROR] {e}")
        return False


if __name__ == "__main__":
    print("=" * 60)
    print("TEST: Conexion con OpenRouter")
    print("=" * 60 + "\n")
    success = test_openrouter()
    print("\n" + "=" * 60)
    if success:
        print("[OK] OpenRouter funciona correctamente!")
    else:
        print("[FALLO] Hubo un problema con OpenRouter.")
    print("=" * 60)
    sys.exit(0 if success else 1)
