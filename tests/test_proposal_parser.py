"""Test unitario para el parser de propuestas JSON."""

import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.core.ai_client import is_finish_request, parse_proposals


def test_is_finish_request():
    print("Test: is_finish_request()")

    # Casos positivos
    assert is_finish_request("listo") == True
    assert is_finish_request("eso es todo") == True
    assert is_finish_request("genera el calendario") == True
    assert is_finish_request("organiza mi mes") == True
    assert is_finish_request("planifica") == True
    assert is_finish_request("empecemos") == True
    assert is_finish_request("dale, crea las propuestas") == True

    # Casos negativos
    assert is_finish_request("hola") == False
    assert is_finish_request("quiero aprender python") == False
    assert is_finish_request("") == False

    print("  [OK] Deteccion de finalizacion funciona correctamente")


def test_parse_proposals_valid_json():
    print("Test: parse_proposals() con JSON valido")

    response = '''
    Aqui tienes tus propuestas, genio:

    ```json
    {
      "proposal_a": {
        "tasks": [
          {"day": 5, "title": "Estudiar Python", "description": "2 horas"},
          {"day": 10, "title": "Hacer ejercicio", "description": "30 min"}
        ]
      },
      "proposal_b": {
        "tasks": [
          {"day": 5, "title": "Estudiar Python + practica", "description": "2.5 horas"},
          {"day": 10, "title": "Cardio + pesas", "description": "45 min"}
        ]
      }
    }
    ```
    '''

    result = parse_proposals(response)
    assert result is not None
    assert "proposal_a" in result
    assert "proposal_b" in result
    assert len(result["proposal_a"]["tasks"]) == 2
    assert len(result["proposal_b"]["tasks"]) == 2
    assert result["proposal_a"]["tasks"][0]["day"] == 5
    assert result["proposal_a"]["tasks"][0]["title"] == "Estudiar Python"

    print("  [OK] JSON valido parseado correctamente")


def test_parse_proposals_embedded_json():
    print("Test: parse_proposals() con JSON envuelto en texto")

    response = '''
    Bueno, aqui va tu plan. Espero que no colapses.

    {
      "proposal_a": {
        "tasks": [
          {"day": 1, "title": "Tarea A", "description": ""}
        ]
      },
      "proposal_b": {
        "tasks": [
          {"day": 1, "title": "Tarea B mejorada", "description": "Con extras"}
        ]
      }
    }

    Recuerda: no soy tu asistente personal, soy tu mentor.
    '''

    result = parse_proposals(response)
    assert result is not None
    assert len(result["proposal_a"]["tasks"]) == 1
    assert result["proposal_b"]["tasks"][0]["title"] == "Tarea B mejorada"

    print("  [OK] JSON envuelto en texto parseado correctamente")


def test_parse_proposals_invalid_json():
    print("Test: parse_proposals() con JSON invalido")

    response = "Esto es solo texto sin JSON"
    result = parse_proposals(response)
    assert result is None

    print("  [OK] JSON invalido retorna None")


def test_parse_proposals_validation():
    print("Test: parse_proposals() validacion de tareas")

    response = '''
    {
      "proposal_a": {
        "tasks": [
          {"day": 0, "title": "Dia invalido", "description": ""},
          {"day": 32, "title": "Dia invalido", "description": ""},
          {"day": 5, "title": "", "description": ""},
          {"day": 15, "title": "Tarea valida", "description": "Bien"}
        ]
      },
      "proposal_b": {
        "tasks": [
          {"day": 20, "title": "Otra valida", "description": ""}
        ]
      }
    }
    '''

    result = parse_proposals(response)
    assert result is not None
    # Solo la tarea valida debe quedar en A
    assert len(result["proposal_a"]["tasks"]) == 1
    assert result["proposal_a"]["tasks"][0]["title"] == "Tarea valida"
    assert len(result["proposal_b"]["tasks"]) == 1

    print("  [OK] Validacion de tareas funciona correctamente")


def main():
    print("=" * 60)
    print("TEST: Parser de Propuestas JSON")
    print("=" * 60 + "\n")

    test_is_finish_request()
    test_parse_proposals_valid_json()
    test_parse_proposals_embedded_json()
    test_parse_proposals_invalid_json()
    test_parse_proposals_validation()

    print("\n" + "=" * 60)
    print("[OK] Todos los tests de parser pasaron correctamente")
    print("=" * 60)


if __name__ == "__main__":
    main()
