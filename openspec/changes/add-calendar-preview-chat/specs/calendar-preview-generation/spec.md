## ADDED Requirements

### Requirement: Generacion de Propuesta A (fiel a metas del usuario)
El sistema DEBE generar una propuesta de calendario (Propuesta A) que contenga unicamente las metas y tareas que el usuario explicitamente pidio, distribuidas en los dias del mes actual.

#### Scenario: Usuario describe metas para el mes
- **WHEN** el usuario describe sus metas y tareas en el chat
- **AND** la IA detecta que el usuario ha terminado de compartir metas
- **THEN** la IA genera la Propuesta A con las tareas exactas que el usuario solicito
- **AND** cada tarea incluye `day` (dia del mes), `title` (titulo) y opcionalmente `description`

#### Scenario: Formato JSON estructurado
- **WHEN** la IA genera las propuestas
- **THEN** el formato de salida DEBE ser un bloque JSON con la siguiente estructura:
  ```json
  {
    "proposal_a": {
      "tasks": [
        {"day": 5, "title": "Estudiar Python", "description": "2 horas"}
      ]
    },
    "proposal_b": {
      "tasks": [
        {"day": 5, "title": "Estudiar Python + practica", "description": "2.5 horas con ejercicios"}
      ]
    }
  }
  ```

### Requirement: Generacion de Propuesta B (optimizada con sugerencias del mentor)
El sistema DEBE generar una segunda propuesta (Propuesta B) que incluya las metas del usuario MAS optimizaciones, sugerencias de habilidades adicionales y eliminacion de redundancias, todo con la personalidad Tony Stark.

#### Scenario: Propuesta B con optimizaciones
- **WHEN** la IA genera las propuestas tras la negociacion
- **THEN** la Propuesta B DEBE incluir:
  - Todas las metas del usuario adaptadas a sus horarios libres
  - Sugerencias de habilidades extra o tareas complementarias
  - Optimizaciones de tiempo (agrupar tareas similares, eliminar redundancias)
  - Mensaje explicativo de los cambios sugeridos en tono Tony Stark

#### Scenario: Filtro de sobrecarga en propuestas
- **WHEN** las metas del usuario exceden su capacidad segun su rutina
- **THEN** la Propuesta B DEBE recortar o redistribuir tareas
- **AND** debe incluir una nota sarcastica explicando por que no se puede todo ("Hey, frena un poco, Stark no construyo el Mark 1 en un dia...")

### Requirement: Deteccion automatica de finalizacion de metas
El sistema DEBE detectar cuando el usuario ha terminado de describir sus metas, ya sea explicitamente (diciendo "listo", "eso es todo") o implicitamente (la IA pregunta confirmacion tras detectar pausa).

#### Scenario: Deteccion explicita
- **WHEN** el usuario escribe frases como "listo", "eso es todo", "genera el calendario"
- **THEN** el sistema DEBE iniciar la generacion de propuestas

#### Scenario: Deteccion implicita
- **WHEN** el usuario deja de agregar nuevas metas tras un mensaje de rutina
- **THEN** la IA DEBE preguntar "¿Quieres que genere las propuestas de calendario?"
- **AND** si el usuario confirma, iniciar la generacion

### Requirement: Parsing robusto de respuestas JSON
El sistema DEBE parsear las respuestas JSON de la IA de forma robusta, manejando errores y extrayendo el bloque JSON incluso si viene envuelto en texto adicional.

#### Scenario: JSON valido
- **WHEN** la IA responde con un JSON bien formado
- **THEN** el sistema extrae `proposal_a` y `proposal_b` correctamente

#### Scenario: JSON envuelto en texto
- **WHEN** la IA responde con texto adicional alrededor del JSON
- **THEN** el sistema DEBE extraer solo el bloque JSON usando heuristica (buscar primer `{` y ultimo `}`)

#### Scenario: JSON invalido
- **WHEN** la IA responde sin JSON o con JSON malformado
- **THEN** el sistema DEBE mostrar un error al usuario
- **AND** permitirle volver al chat para reformular
