"""Test de conexion real con Gemini para verificar que el chat funciona."""

import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.core.ai_client import AIClient


def test_gemini_connection():
    """Prueba la conexion con Gemini usando la API key configurada."""
    print("=" * 60)
    print("TEST: Conexion con Gemini API")
    print("=" * 60)

    try:
        # Cargar la API key del perfil
        from src.core.profile_manager import ProfileManager
        pm = ProfileManager()

        api_key = pm.data.get("api_key", "")
        provider = pm.data.get("api_provider", "gemini")

        print(f"Proveedor: {provider}")
        print(f"API Key (primeros 10 chars): {api_key[:10]}...")

        if not api_key:
            print("[FALLO] No hay API key configurada en profile.json")
            return False

        # Crear cliente
        client = AIClient(api_key=api_key, provider=provider)
        print("\n1. Validando API key...")

        if client.validate_key():
            print("   [OK] API key valida - Gemini respondio correctamente")
        else:
            print("   [FALLO] API key invalida o sin acceso")
            return False

        # Probar una conversacion simple
        print("\n2. Enviando mensaje de prueba...")
        messages = [
            {"role": "user", "content": "Hola Kree, soy Pablo. Este mes quiero aprender Python y hacer ejercicio 3 veces por semana. Tambien trabajo de lunes a viernes de 9am a 6pm. Ayudame a organizar mi mes."}
        ]

        response = client.chat(messages, temperature=0.7)

        if response and len(response) > 10:
            print("   [OK] Gemini respondio con un mensaje valido")
            print(f"\n   Respuesta (primeros 200 chars):\n   {response[:200]}...")
            return True
        else:
            print("   [FALLO] La respuesta esta vacia o es muy corta")
            return False

    except Exception as exc:
        error_str = str(exc)
        print(f"\n   [ERROR] {exc}")

        if "429" in error_str or "RESOURCE_EXHAUSTED" in error_str:
            print("\n   *** ERROR 429: Cuota agotada ***")
            print("   Has alcanzado el limite de requests gratuitos de Gemini.")
            print("   Soluciones:")
            print("   1. Espera unos minutos y vuelve a intentar")
            print("   2. Crea una nueva API key en aistudio.google.com/app/apikey")
            print("   3. Considera actualizar a un plan de pago")
        return False


def test_chat_with_context():
    """Prueba una conversacion con contexto del perfil."""
    print("\n" + "=" * 60)
    print("TEST: Chat con contexto de perfil")
    print("=" * 60)

    try:
        from src.core.profile_manager import ProfileManager
        from src.core.ai_client import AIClient

        pm = ProfileManager()
        client = AIClient(
            api_key=pm.data.get("api_key", ""),
            provider=pm.data.get("api_provider", "gemini"),
        )

        # Construir contexto del perfil
        p = pm.data
        r = p.get("routine", {})
        profile_text = (
            f"Nombre: {p.get('user_name')}\n"
            f"Estudios: {r.get('studies', {}).get('description')} ({r.get('studies', {}).get('schedule')})\n"
            f"Trabajo: {r.get('work', {}).get('description')} ({r.get('work', {}).get('schedule')})\n"
            f"Metas: {r.get('long_term_goals')}\n"
            f"Sueño: {r.get('sleep', {}).get('bedtime')} - {r.get('sleep', {}).get('wake_time')}\n"
            f"Descanso: {r.get('rest_time')}"
        )

        print(f"Contexto del perfil:\n{profile_text}\n")

        messages = [
            {"role": "system", "content": f"Contexto del usuario:\n{profile_text}"},
            {"role": "user", "content": "Quiero organizar mi mes de mayo. Dame una propuesta de calendario."},
        ]

        print("Enviando mensaje con contexto...")
        response = client.chat(messages)

        if response and len(response) > 20:
            print("[OK] Respuesta recibida correctamente")
            print(f"\nRespuesta:\n{response[:300]}...")
            return True
        else:
            print("[FALLO] Respuesta invalida")
            return False

    except Exception as exc:
        print(f"[ERROR] {exc}")
        return False


def main():
    print("\n" + "=" * 60)
    print("KREE CALENDAR - TEST DE CONEXION CON IA")
    print("=" * 60 + "\n")

    results = []

    # Test 1: Conexion basica
    results.append(("Conexion Gemini", test_gemini_connection()))

    # Test 2: Chat con contexto
    results.append(("Chat con perfil", test_chat_with_context()))

    # Resumen
    print("\n" + "=" * 60)
    print("RESULTADOS")
    print("=" * 60)

    for name, ok in results:
        status = "[OK]" if ok else "[FALLO]"
        print(f"{status} {name}")

    if all(ok for _, ok in results):
        print("\n[OK] Todos los tests pasaron. El chat funcionara correctamente.")
    else:
        print("\n[FALLO] Algunos tests fallaron. Revisa los errores arriba.")

    return all(ok for _, ok in results)


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
