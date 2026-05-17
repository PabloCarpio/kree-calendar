## ADDED Requirements

### Requirement: Personalidad Tony Stark en el System Prompt
El sistema DEBE configurar el motor de IA con un System Prompt que defina el rol como psicólogo de alto rendimiento, gestor de proyectos de vida y mentor ejecutivo con tono empático, sarcástico, eufórico y seguro, inspirado en Tony Stark.

#### Scenario: Inicio de conversación de planificación
- **WHEN** el usuario inicia una sesión de planificación mensual
- **THEN** el sistema envía el System Prompt completo a la API de OpenCode Go
- **AND** la IA responde con la personalidad definida (tono Stark, analogías empresariales/ingeniería)

### Requirement: Procesamiento cruzado con rutina del usuario
El sistema DEBE enviar el contenido de `profile.json` como contexto en cada conversación de planificación para que la IA cruce las metas del usuario con sus horarios y tiempos de descanso obligatorios.

#### Scenario: Usuario propone metas mensuales
- **WHEN** el usuario escribe sus metas e ideas para el mes en el chat
- **THEN** el sistema envía a la IA el mensaje del usuario junto con el perfil de rutina
- **AND** la IA responde considerando los horarios ocupados y tiempos de descanso del usuario

### Requirement: Filtro de sobrecarga por IA
El sistema DEBE permitir que la IA detecte cuando el usuario está proponiendo demasiadas tareas o metas irreales y responda frenando al usuario de forma directa y sarcástica.

#### Scenario: Usuario sobrecarga el calendario
- **WHEN** el usuario solicita más tareas de las que sus horarios libres permiten completar
- **THEN** la IA responde con un mensaje de freno directo y sarcástico (estilo Tony Stark)
- **AND** sugiere recortar o priorizar las metas propuestas

### Requirement: Generación de dos propuestas de calendario
El sistema DEBE generar dos propuestas de calendario mensual tras la negociación en el chat: Propuesta A (fiel a lo solicitado) y Propuesta B (optimizada con sugerencias del mentor).

#### Scenario: Finalización de negociación en chat
- **WHEN** el usuario confirma que ha terminado de compartir sus metas
- **THEN** el sistema solicita a la IA generar dos propuestas de calendario
- **AND** la Propuesta A contiene estrictamente lo solicitado adaptado a horarios libres
- **AND** la Propuesta B incluye optimizaciones, habilidades extra y eliminación de redundancias sugeridas por la IA

### Requirement: Historial de conversación por mes
El sistema DEBE mantener un historial de chat independiente para cada mes, permitiendo al usuario "Seguir Planificando" en cualquier momento.

#### Scenario: Reanudar planificación de un mes
- **WHEN** el usuario selecciona un mes del sidebar y presiona "Seguir Planificando"
- **THEN** el sistema carga el historial de conversación de ese mes
- **AND** permite al usuario inyectar nuevas tareas o metas de última hora

#### Scenario: Limpieza post-exportación
- **WHEN** el usuario exporta exitosamente el calendario de un mes
- **THEN** el sistema borra el historial de chat de ese mes
- **AND** resetea el chat a su estado inicial en blanco con el logo del lobo Pixel Art
