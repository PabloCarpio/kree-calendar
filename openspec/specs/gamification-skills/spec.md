## ADDED Requirements

### Requirement: Detección de mes completado
El sistema DEBE detectar cuando todas las tareas de un mes han sido marcadas como completadas.

#### Scenario: Marcar última tarea pendiente
- **WHEN** el usuario marca la última tarea sin completar de un mes como hecha
- **THEN** el sistema evalúa que el 100% de las tareas del mes están completadas
- **AND** activa el flujo de generación de habilidad

### Requirement: Generación de habilidad por IA
El sistema DEBE solicitar a la IA la generación de una nueva habilidad/insignia basada en las tareas completadas durante el mes.

#### Scenario: Crear insignia mensual
- **WHEN** un mes se marca como completado al 100%
- **THEN** el sistema envía a la IA un prompt con el resumen de tareas logradas
- **AND** la IA responde con un nombre creativo para la habilidad y una breve descripción
- **AND** el sistema almacena la habilidad en el perfil del usuario

#### Scenario: Almacenar habilidad en perfil
- **WHEN** la IA genera el nombre y descripción de la habilidad
- **THEN** el sistema añade el objeto habilidad al array de habilidades en `data/profile.json`
- **AND** incluye el mes, año, nombre de la habilidad, descripción y timestamp

### Requirement: Visualización de habilidades en perfil
El sistema DEBE mostrar el listado de habilidades adquiridas en la vista de perfil del usuario.

#### Scenario: Ver portafolio de habilidades
- **WHEN** el usuario navega a la pestaña de perfil
- **THEN** el sistema muestra una lista de insignias/habilidades obtenidas mes a mes
- **AND** cada habilidad muestra su nombre, descripción, mes/año de obtención
